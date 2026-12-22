---
type: Contract
id: arkeology.tools.verification
title: arkeology.tools.verification
description: The add_artifact_verification MCP tool — records that someone verified an own-namespace artifact's content by appending one {by, at} event to its verified annotation, once per event, without touching the object, its vectors or any other annotation.
tags: []
status: stable
okf_version: "0.2"
sources:
  - resource: docs/specs/p15-t83-verified.md
    title: "T83 — verified Annotation, add_artifact_verification, and the \"Unverified Since Revised\" Flag"
    last_modified: 2026-12-15T11:27:43Z
  - resource: docs/specs/p15-t79-provenance.md
    title: "T79 — Provenance: generated / revised; Drop date, author_role, timestamp"
    last_modified: 2026-12-22T14:46:52Z
  - resource: docs/specs/p15-t80-revision-history.md
    title: "T80 — Revision-History Annotation + Shared Compare-and-Swap Append Helper"
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/contracts/data/s3-annotations.artifact.md
    title: s3-annotations.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3.artifact.md
    title: s3.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3vectors.artifact.md
    title: s3vectors.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
generated:
  by: "axians-architect/claude-opus-5-6"
  at: 2026-12-22T15:02:00Z
verified:
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.tools.verification

## Scope

The verification boundary: the only tool that records a verification of an artifact that already exists.
One call records one event on one own-namespace artifact. Reading the events back, and the advisory flag
computed from them, belong to `read_artifact`.

## Symbols

### add_artifact_verification

```python
async def add_artifact_verification(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface | None = None,
    artifact_id: str,
    verification: dict[str, str],
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`.

- `access_denied` — `artifact_id` is not in the server's own write prefix. Returned before any storage
  call.
- `validation_error` — nothing was written. Returned when:
  - `verification` is not a valid block, naming the field, before any storage call: a missing `by`, a key
    other than `by` and `at`, a `by` that is not an actor (`human:<id>`, `process:<id>` or
    `<producer>/<version>`), or an `at` that does not parse as ISO 8601 with a UTC offset, a bare date
    included;
  - the list with this event added would exceed the annotation payload limit.
- `not_found` — no object exists at `artifact_id`, or it was deleted while the call ran.
- `corrupt_metadata` — the stored verifications cannot be read. The message names `verified` and never
  carries the payload. Nothing was written.
- `conflict` — a concurrent rewrite of the object defeated every attempt of the bounded compare-and-swap
  cycle. Nothing was written.
- `annotation_unavailable` — the annotation store is unavailable or access to it is denied.
- `credential_error` — an AWS call raised `CredentialError`.
- `internal_error` — any otherwise unhandled exception.

**Invariants**

- Own namespace only, tested via `startswith(scope + "/")`. A foreign artifact is refused whatever its
  tier or visibility.
- **The verifications are the only thing written.** The call makes no object PUT, no vector write and no
  Bedrock call. The object's content, ETag and metadata stay as they were, `generated`, `revised`,
  `last_edited_ulid`, `archived` and `status` included, and so does every other annotation, the revision
  history included. A verification therefore never makes a citing synthesis look stale and never moves
  the token an update's `if_match` takes.
- **An event is recorded once.** Two events are the same when `by` is the same string and `at` is the
  same instant, compared as parsed times: `2026-04-02T10:00:00+02:00` and `2026-04-02T08:00:00Z` are one
  event. Recording a stored event again writes nothing and succeeds. The same `at` with another `by`, or
  the same `by` with another `at`, is another event.
- The comparison runs on the list read inside each compare-and-swap attempt, so two concurrent identical
  calls that serialise on it record one event. A comparison made before the cycle would not be atomic with
  the write.
- **The block is resolved once per call.** `by` is kept verbatim. A supplied `at` is converted to UTC and
  truncated to whole seconds; an omitted one takes the server's clock. Every attempt records the same
  event.
- **A call that omits `at` is never a repeat of an earlier call**: it stands for a new event at the time it
  is made.
- `at` is not compared with `generated`, `revised` or the clock. A past time is accepted, and so is a
  future one, although a future one keeps the read-time flag off until a later revision.
- No archive or lifecycle check runs: an archived, deprecated or draft artifact can be verified.
- An unreadable stored list is never written over, and a failed read is never taken for an empty list.
- The compare-and-swap cycle runs at most `CAS_MAX_ATTEMPTS` attempts, and is guarded by the *object's*
  ETag. It detects a concurrent rewrite of the object, not a concurrent annotation write. The residuals
  accepted in `s3-annotations.artifact` apply unmitigated, and in each of them a call that reported success
  can leave an event missing: two verifications of one artifact at the same instant, a verification that
  lands just before an update, archive or lifecycle change rewrites the object, and one that reads while
  such a rewrite has not yet restored the annotations.
- No failure-log entry is ever written and no response carries `failure_logged`: the one write either
  lands or does not, so there is no partial state to repair.

**Preconditions**

- `artifact_id` is a full own-namespace key, as the write and read tools return it.
- `verification.by` names the verifier truthfully. The server checks its form only.
- A caller that may repeat the call, after a timeout or on a re-run, supplies `at`. Only then is the
  repeat recognised.

**Postconditions**

- On success, returns `{"artifact_id": str, "verification": {"by": str, "at": str}}` with the resolved
  values, so a caller that omitted `at` learns the time recorded. The response is the same whether the
  event was added or was already stored, and it does not carry the list.
- On success the event is in the artifact's verifications. A new one is last, whatever its `at`, because
  the list is in the order recorded.
