"""Observes what a single ``GetVectors`` call returns when its key list mixes keys that
exist with keys that do not — the one behaviour the numbered-vector-keys design (T92) rests on.
It was first observed on 2026-12-15, on an index in ``ENHANCED`` mode, and this file is kept as
a gate run by hand before a release, so a later change in AWS's behaviour is noticed.

Context — T92 reads every vector of one artifact with one ``GetVectors`` over the 100 keys
``{artifact_id}#0`` to ``{artifact_id}#99`` and treats the keys that come back as the
artifact's complete vector set (R4). Delete, purge and the freshness clean-up then delete
exactly those keys (R5). That only works if the call returns the keys that exist and simply
omits the others. AWS does not document the mixed case. The earlier calibration of 2026-11-12
had made only requests whose keys were *all* present or *all* missing. If real AWS raised,
padded the response with placeholders, or reported the absent keys in some other field, T92's
design would have to change, so the integration suite keeps this observation.

What it does, against real AWS, under the run-scoped ``integration-tests/<run-id>`` prefix:

1. Reports what ``GetIndex`` says about the index (mode, dimension, data type), so a claim
   such as "measured on an ``ENHANCED`` index" can be checked against the index itself.
2. Writes five vectors for one artifact under ``#0`` to ``#4`` and issues **one** ``GetVectors``
   over ``#0`` to ``#99`` of that artifact, asking for metadata and not data, as R4 does.
3. Separately observes a ``GetVectors`` over ``#0`` to ``#99`` of an artifact that holds no
   vector at all.

Everything it finds is logged as one ``CALIBRATION_SUMMARY`` JSON block. It asserts what T92
records: the mixed request answers with status 200 and exactly the five stored keys, each once
and each with its metadata, and without an error; the all-absent request does not raise and
returns no vector. What else AWS sends (the index's mode, the response's field names) is
reported and not asserted.

The raw HTTP response body is captured alongside botocore's parsed response, because botocore
parses only the fields its bundled service model declares: a field AWS returns that the installed
botocore does not know (the index mode, an error list for absent keys) would otherwise vanish
before this file could report it. Only the field names of ``GetIndex``'s answer, plus a few
configuration values, are logged — never its ARN or the bucket and index names.

Cleanup is the session-scoped ``isolate_run_scope`` teardown in conftest.py, which deletes
every S3 object and vector written under the ephemeral prefix; the vectors carry the run's
write prefix as their ``scope`` metadata so that teardown finds them. This file writes nowhere
else and adds no cleanup of its own.

Run with ``-s --log-cli-level=INFO`` to see the calibration findings.
"""

import hashlib
import json
import logging
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any

import botocore
import pytest
from botocore.client import BaseClient
from botocore.exceptions import ClientError

from arkeology.clients.vectors import VectorsClientImpl
from arkeology.config import Settings

logger = logging.getLogger(__name__)

# The full range T92 R4 requests: always 100 slots, never derived from EMBED_MAX_SECTIONS.
_REQUESTED_SLOTS = 100
# How many of those slots the artifact actually holds: #0 to #4.
_STORED_SLOTS = 5
_DATE = "2026-12-15"
_RUN_PREFIX_ROOT = "integration-tests/"

# GetIndex fields whose value is safe to log; any field whose name mentions "mode" is logged
# too, because the index mode is exactly what an older botocore does not declare.
_INDEX_VALUE_FIELDS = frozenset({"dimension", "dataType", "distanceMetric"})


@pytest.fixture(scope="session")
def vectors(integration_settings: Settings) -> VectorsClientImpl:
    return VectorsClientImpl(
        region=integration_settings.aws_region,
        profile=integration_settings.aws_profile,
        bucket=integration_settings.vectors_bucket,
        index=integration_settings.vectors_index,
    )


@dataclass(frozen=True)
class _RawResponse:
    """What came over the wire for one call, before botocore parsed it."""

    status_code: int | None
    body: Any  # the decoded JSON body, or the undecodable text


@contextmanager
def _raw_responses(client: BaseClient, operation: str) -> Iterator[list[_RawResponse]]:
    """Collect the raw response of every ``operation`` call made inside the block.

    Registers on botocore's ``before-parse`` event, which fires with the undecoded HTTP
    response, and unregisters on exit. A retried call appends once per attempt; callers read
    the last.
    """
    event = f"before-parse.s3vectors.{operation}"
    captured: list[_RawResponse] = []

    def handler(response_dict: dict[str, Any], **_: Any) -> None:
        raw_body = response_dict.get("body") or b""
        text = raw_body.decode() if isinstance(raw_body, bytes) else str(raw_body)
        try:
            body: Any = json.loads(text) if text else None
        except ValueError:
            body = text
        captured.append(_RawResponse(response_dict.get("status_code"), body))

    client.meta.events.register(event, handler)
    try:
        yield captured
    finally:
        client.meta.events.unregister(event, handler)


@dataclass(frozen=True)
class _GetVectorsObservation:
    """One ``GetVectors`` call: what was asked, what AWS answered, and whether it raised."""

    requested: int
    parsed: dict[str, Any] = field(default_factory=dict)
    raw: _RawResponse | None = None
    error: str | None = None

    @property
    def returned_keys(self) -> list[str]:
        """The keys in botocore's parsed ``vectors`` list, in the order AWS sent them — the
        list the vectors client reads and nothing else."""
        return [item["key"] for item in self.parsed.get("vectors", [])]


def _observe_get_vectors(
    client: BaseClient, bucket: str, index: str, keys: list[str]
) -> _GetVectorsObservation:
    """One ``GetVectors`` with metadata and no data, recording a raised ``ClientError``
    instead of propagating it so the failure is reported rather than only thrown."""
    parsed: dict[str, Any] = {}
    error: str | None = None
    with _raw_responses(client, "GetVectors") as raw:
        try:
            parsed = client.get_vectors(
                vectorBucketName=bucket,
                indexName=index,
                keys=keys,
                returnData=False,
                returnMetadata=True,
            )
        except ClientError as exc:
            details = exc.response.get("Error", {})
            error = f"{details.get('Code')}: {details.get('Message')}"
    return _GetVectorsObservation(
        requested=len(keys), parsed=parsed, raw=raw[-1] if raw else None, error=error
    )


def _raw_vectors(observation: _GetVectorsObservation) -> list[dict[str, Any]]:
    """The entries of the raw body's ``vectors`` list, whatever fields they carry."""
    body = observation.raw.body if observation.raw else None
    entries = body.get("vectors", []) if isinstance(body, dict) else []
    return [entry for entry in entries if isinstance(entry, dict)]


def _summarise(observation: _GetVectorsObservation, stored_keys: set[str]) -> dict[str, Any]:
    """Everything worth knowing about one call, as plain JSON-serialisable data."""
    returned = observation.returned_keys
    raw_entries = _raw_vectors(observation)
    raw_body = observation.raw.body if observation.raw else None
    return {
        "keys_requested": observation.requested,
        "raised": observation.error is not None,
        "error": observation.error,
        "http_status": observation.raw.status_code if observation.raw else None,
        "vectors_returned": len(returned),
        "returned_keys": sorted(returned),
        "duplicate_keys": len(returned) - len(set(returned)),
        # An entry for a key that was never stored: a placeholder standing in for an absent key.
        "entries_for_unstored_keys": sorted(set(returned) - stored_keys),
        "stored_keys_not_returned": sorted(stored_keys - set(returned)),
        "entries_without_metadata": sorted(
            entry.get("key", "<no key>") for entry in raw_entries if not entry.get("metadata")
        ),
        # The response shape: every field AWS sent, versus the ones botocore kept.
        "raw_top_level_fields": sorted(raw_body) if isinstance(raw_body, dict) else raw_body,
        "parsed_top_level_fields": sorted(k for k in observation.parsed if k != "ResponseMetadata"),
        "raw_entry_field_sets": sorted({tuple(sorted(entry)) for entry in raw_entries}),
        "raw_vectors_count": len(raw_entries),
    }


def _describe_index(client: BaseClient, bucket: str, index: str) -> dict[str, Any]:
    """What ``GetIndex`` reports about the index, from the raw body so that a field the
    installed botocore does not declare (the index mode, in botocore 1.43.67 and older) is
    still seen."""
    with _raw_responses(client, "GetIndex") as raw:
        parsed = client.get_index(vectorBucketName=bucket, indexName=index)
    body = raw[-1].body if raw else None
    raw_index = body.get("index", {}) if isinstance(body, dict) else {}
    mode_fields = sorted(name for name in raw_index if "mode" in name.lower())
    return {
        "botocore": botocore.__version__,
        "fields_reported_by_aws": sorted(raw_index),
        "fields_parsed_by_botocore": sorted(parsed.get("index", {})),
        "fields_dropped_by_botocore": sorted(set(raw_index) - set(parsed.get("index", {}))),
        "values": {
            name: value
            for name, value in raw_index.items()
            if name in _INDEX_VALUE_FIELDS or name in mode_fields
        },
        "mode_reported": bool(mode_fields),
    }


def _artifact_id(scope: str, slug: str) -> str:
    """Shaped like write_artifact's: ``{write_prefix}/{type}-{date}-{slug}-{hash8}.md``."""
    digest = hashlib.sha256(slug.encode()).hexdigest()[:8]
    return f"{scope}/code_review-{_DATE}-{slug}-{digest}.md"


def _metadata(artifact_id: str, scope: str) -> dict[str, Any]:
    """The filterable fields write_artifact stores, with the same types. ``scope`` is what
    the session teardown deletes by, so it must be the run's write prefix exactly."""
    return {
        "artifact_id": artifact_id,
        "scope": scope,
        "type": "code_review",
        "tier": 2,
        "status": "active",
        "visibility": "shared",
        "date": _DATE,
    }


def _numbered_keys(artifact_id: str, count: int) -> list[str]:
    return [f"{artifact_id}#{n}" for n in range(count)]


@pytest.mark.integration
def test_get_vectors_returns_exactly_the_stored_keys_of_a_mixed_request(
    integration_settings: Settings, vectors: VectorsClientImpl
) -> None:
    """One GetVectors over ``#0..#99`` of an artifact holding ``#0..#4`` returns exactly those
    five keys, each once and with its metadata, and a request over an artifact with no vectors
    returns none; everything else AWS sends is reported, not asserted."""
    settings = integration_settings
    scope = settings.write_prefix
    # The run scope is the only place this file may write; refuse anything else outright.
    assert scope.startswith(_RUN_PREFIX_ROOT), f"refusing to write outside the run scope: {scope}"

    # The raw boto3 client is the point: the wrapper's get_vectors keeps only key, metadata
    # and data, hiding every other field this calibration exists to look for.
    client: BaseClient = vectors._client
    bucket = settings.vectors_bucket
    index = settings.vectors_index

    index_report = _describe_index(client, bucket, index)
    dimension = int(index_report["values"]["dimension"])

    populated_id = _artifact_id(scope, "calibration-getvectors-mixed-populated")
    # Nothing is ever written for this one — it exists only to be asked about.
    empty_id = _artifact_id(scope, "calibration-getvectors-mixed-empty")

    stored_keys = _numbered_keys(populated_id, _STORED_SLOTS)
    vectors.put_vectors_batch(
        [
            {
                "key": key,
                # A distinct non-zero unit vector per key: a zero vector has no defined
                # cosine distance, and distinct data rules out dedup by content.
                "vector": [1.0 if position == slot else 0.0 for position in range(dimension)],
                "metadata": _metadata(populated_id, scope),
            }
            for slot, key in enumerate(stored_keys)
        ]
    )

    mixed = _observe_get_vectors(
        client, bucket, index, _numbered_keys(populated_id, _REQUESTED_SLOTS)
    )
    all_absent = _observe_get_vectors(
        client, bucket, index, _numbered_keys(empty_id, _REQUESTED_SLOTS)
    )

    summary = {
        "index": index_report,
        "mixed_request": _summarise(mixed, set(stored_keys)),
        "all_absent_request_on_an_artifact_with_no_vectors": _summarise(all_absent, set()),
    }
    logger.info("CALIBRATION_SUMMARY\n%s", json.dumps(summary, indent=2, default=str))
    if not index_report["mode_reported"]:
        logger.info(
            "GetIndex's raw response carries no field naming an index mode (fields: %s), so "
            "the API does not say whether this index is CLASSIC or ENHANCED",
            index_report["fields_reported_by_aws"],
        )

    # The property T92 needs: a mixed request returns the keys that exist and nothing else,
    # and does not fail.
    assert mixed.error is None, f"the mixed GetVectors raised: {mixed.error}"
    assert set(mixed.returned_keys) == set(stored_keys), (
        f"mixed GetVectors over #0..#{_REQUESTED_SLOTS - 1} returned "
        f"{sorted(mixed.returned_keys)}, expected exactly {sorted(stored_keys)}"
    )
    # The all-absent request returned without raising when it was first observed on
    # 2026-11-12; the same property from the other side.
    assert all_absent.error is None, f"the all-absent GetVectors raised: {all_absent.error}"
    # The rest of what T92 records as observed, so a later change in AWS's answer fails here
    # and does not have to be read out of the log.
    # Read from the observation itself and not from the logged summary: this guard must not
    # assert on a summary key that nothing in src/ defines.
    mixed_status = mixed.raw.status_code if mixed.raw else None
    assert mixed_status == 200, f"mixed GetVectors status: {mixed_status}"
    assert len(mixed.returned_keys) == len(set(mixed.returned_keys)), (
        "the mixed GetVectors returned a key twice"
    )
    without_metadata = [
        str(entry.get("key", "<no key>"))
        for entry in _raw_vectors(mixed)
        if not entry.get("metadata")
    ]
    assert not without_metadata, f"entries without metadata: {without_metadata}"
    assert not all_absent.returned_keys, (
        f"the all-absent GetVectors returned {sorted(all_absent.returned_keys)}, expected none"
    )
