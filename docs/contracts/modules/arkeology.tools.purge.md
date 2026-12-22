---
type: Contract
id: arkeology.tools.purge
title: arkeology.tools.purge
description: The purge_archived MCP tool — hard-deletes every archived artifact in the own namespace, cascading to a non-archived synthesis whose every Arkeology source is in the purge set, and reporting per-artifact outcomes rather than aborting on first failure.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p3-t13-purge-archived.md
    title: T13 — Purge Archived Tool
    last_modified: 2026-11-09T12:01:40Z
  - resource: docs/specs/p3-t12-delete-artifact.md
    title: T12 — Delete Artifact Tool
    last_modified: 2026-11-09T12:01:40Z
  - resource: docs/architecture-decisions/adr-2026-05-29-aws-backend-selection.md
    title: AWS S3 + S3 Vectors + Bedrock as the Storage and Embedding Backend
    last_modified: 2026-12-16T09:40:02Z
  - resource: docs/specs/p15-t92-numbered-vector-keys.md
    title: T92 — Numbered Vector Keys and Per-Artifact Vector Access by Key
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p1-t3-aws-client-layer.md
    title: T3 — AWS Client Layer
    last_modified: 2026-12-16T09:42:42Z
  - resource: .docs/reviews/architecture-review-2026-11-10-arkeology.md
    title: "Architecture review — Arkeology (whole design record)"
    last_modified: 2026-11-10T11:21:17Z
  - resource: docs/specs/p15-t76-archived-boolean.md
    title: T76 — Archive Marker status → archived (bool)
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t77-open-type-list.md
    title: T77 — Open Type List
    last_modified: 2026-11-15T19:58:25Z
  - resource: docs/specs/p15-t81-lifecycle-status-in-force.md
    title: T81 — OKF Lifecycle status and the In-Force Default View
    last_modified: 2026-12-22T13:29:49Z
  - resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/contracts/data/s3-annotations.artifact.md
    title: s3-annotations.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3vectors.artifact.md
    title: s3vectors.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
generated:
  by: "axians-tech-writer/claude-opus-5"
  at: 2026-09-04T00:00:00Z
revised:
  by: "axians-architect/claude-opus-5-6"
  at: 2026-12-22T16:27:02Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.tools.purge

## Scope

The bulk irreversible destruction boundary. This is the widest-blast-radius tool in the surface —
it deletes an unbounded set in one call — so its confirmation gate, namespace restriction, and
partial-outcome reporting are the contract.

## Symbols

### purge_archived

```python
async def purge_archived(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface | None = None,
    confirm: bool = False,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Systemic failures are a returned dict carrying `"error"` and `"message"`; per-artifact
failures are reported in the `failed` list instead.

- `confirmation_required` — `confirm` was not `True`. Returned before anything is deleted.
- `credential_error` — an AWS call raised `CredentialError`, during discovery, in the cascade check or
  mid-loop. Only the mid-loop case follows a deletion, and it still reports the artifacts already purged
  rather than discarding that progress.
- `annotation_unavailable` — the cascade check could not read a synthesis's links, because the annotation
  store is unavailable or access to it is denied. Nothing was deleted.
- `delete_vectors_failed` / `partial_delete` — surfaced per artifact in `failed`, with the same
  meanings as in `delete_artifact`. A failed read of that artifact's vectors is `delete_vectors_failed`
  too.
- `internal_error` — any otherwise unhandled exception. Any other failed or ambiguous read of a
  synthesis's links is one, and nothing was deleted.

**Invariants**

- `confirm=True` is mandatory; the default is `False`.
- Own namespace only. A foreign artifact is never purged, whatever its archive marker or visibility.
- **Only archived artifacts are eligible**, those whose vector `archived` is the boolean `true`. No other
  artifact is touched except through the cascade below, so `archive_artifact` is a required prior step and
  acts as the deliberate two-stage gate on permanent deletion. Lifecycle `status` plays no part: a
  deprecated artifact that is not archived is not eligible.
- **The cascade deletes a synthesis only when it has at least one Arkeology source and every one of them
  is in the purge set.** A synthesis with one surviving Arkeology source is left intact.
  - Candidates are own-namespace artifacts whose stored `type` is exactly `Synthesis` and whose `archived`
    is `false`.
  - Their `sources` are read from the links annotation, the only store that holds them, and resolved by the
    one link-target resolver in `_scope.py`. A source that resolves to no key, such as a URL, is not
    counted either way, so a synthesis with only such sources, or with none, never cascades. An Arkeology
    source in another namespace is never in the purge set, so it always keeps its synthesis.
- **A synthesis whose sources cannot be judged is never cascaded.** One whose links payload does not decode
  is left intact and counted under `skipped_malformed_count`; one whose object is gone is skipped. Any
  other failed read of a synthesis's links fails the whole call.
- **The whole cascade is decided before the first deletion**, so a call that fails while deciding it has
  deleted nothing.
- Per-artifact deletion follows `delete_artifact`'s vectors-first, S3-second ordering, so a
  worst-case per-artifact failure leaves a recoverable S3 orphan.
- **Each artifact's vectors are read by key.** Each purged or cascade-deleted artifact's vectors are
  found by one `GetVectors` over `{artifact_id}#0` to `{artifact_id}#99` (`s3vectors.artifact`), and
  only the keys it returned are deleted, as in `delete_artifact`. The call's whole-index scans are
  its two namespace-wide discovery steps — the archived artifacts and the cascade candidates — so their
  number does not grow with how many artifacts it purges. A scan or a filtered query per purged
  artifact is the regression this forbids.
- A single artifact's failed deletion does not abort the run. The loop continues and reports.
- `purged_count` and `purged_ids` reflect artifacts **actually fully deleted** — S3 object removed.
  An artifact that failed part-way is in `failed`, never counted as purged.

**Preconditions**

- `confirm=True`, set deliberately.
- The caller has established that every archived artifact in the own namespace is genuinely disposable —
  the tool takes no per-artifact selection, so it cannot express "purge all but this one".

**Postconditions**

- Returns `{"purged_count": int, "purged_ids": [...], "cascade_deleted": [...], "failed": [...]}`.
- `failed` is empty when all succeeded; each entry is
  `{"artifact_id": str, "error": str, "message": str}`.
- `cascade_deleted` lists the cascade syntheses actually deleted, distinct from `purged_ids`.
- `skipped_malformed_count` is present **only when non-zero**. It counts the candidate syntheses whose
  links could not be decoded, each once.
- Re-running after a partially failed run is safe: already-purged artifacts are simply no longer
  discoverable as archived.
