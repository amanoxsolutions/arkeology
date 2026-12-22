---
type: Contract
id: arkeology.tools.delete
title: arkeology.tools.delete
description: The delete_artifact MCP tool — irreversibly removes one own-namespace artifact's S3 object and every one of its vectors, vectors-first so a partial failure leaves a recoverable orphan rather than orphaned vectors, and warns about the syntheses that cite it.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p3-t12-delete-artifact.md
    title: T12 — Delete Artifact Tool
    last_modified: 2026-11-09T12:01:40Z
  - resource: docs/specs/p12-t50-referenced-by-warning.md
    title: T50 — Unified Own-Scope referenced_by Warning on Delete + Archive
    last_modified: 2026-11-15T16:04:49Z
  - resource: docs/specs/p12-t60-narrow-reverse-lookup-warning.md
    title: T60 — Narrow the Delete/Archive Reverse-Lookup Warning to source_artifacts Only
    last_modified: 2026-11-15T20:28:28Z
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

# arkeology.tools.delete

## Scope

The irreversible destruction boundary for a single artifact. For a store whose purpose is never
losing memory, this is the highest-consequence tool in the surface, and its confirmation gate and
ordering guarantees are the contract.

## Symbols

### delete_artifact

```python
async def delete_artifact(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface | None = None,
    artifact_id: str,
    confirm: bool = False,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`.

- `confirmation_required` — `confirm` was not `True`. Returned before anything is deleted.
- `access_denied` — the artifact is not in the own namespace.
- `not_found` — no such artifact in the own namespace.
- `annotation_unavailable` — the referrer check could not read a synthesis's links, because the annotation
  store is unavailable or access to it is denied. Nothing was deleted.
- `delete_vectors_failed` — the vector deletion failed; the S3 object was **not** touched, so the
  artifact remains fully intact and the call is safe to retry.
- `partial_delete` — vectors were deleted but the S3 object removal failed, leaving a recoverable
  S3 orphan that `reconcile_index` can re-index.
- `credential_error` — an AWS call raised `CredentialError`, the referrer check's reads included.
- `internal_error` — any otherwise unhandled exception, any other failed read of the referrer check
  included.

**Invariants**

- `confirm=True` is mandatory. The default is `False`, so an accidental call deletes nothing.
- Own namespace only, tested via `startswith(scope + "/")`. A foreign artifact can never be deleted.
- **Deletion order is vectors-first, S3-second, and may not be reversed.** The worst case under this
  order is an S3 orphan — content still present, searchability lost, fully repairable by
  `reconcile_index`. The reverse order's worst case is orphaned vectors pointing at absent content,
  which is not repairable from the remaining state.
- **The vectors to delete are read by key, and only what was read is deleted.** They are found by
  one `GetVectors` over `{artifact_id}#0` to `{artifact_id}#99`, which returns exactly the keys
  present (`s3vectors.artifact`), and exactly those keys are deleted, in one call; when it returns
  none, no delete call is made. No `ListVectors` scan and no filtered query is made, so the cost
  does not grow with the index every team shares. A failed read fails the call before anything is
  deleted. The referrer check enumerates the own namespace's syntheses, which is not a lookup of this
  artifact, and this invariant does not cover it.
- **The referrer check warns and never blocks because of what it finds.** It completes before anything is
  deleted and covers own-namespace artifacts whose stored `type` is exactly `Synthesis`, whose `archived`
  is `false`, and which list this artifact among their `sources`. Targets are resolved by the one
  link-target resolver in `_scope.py`. The check is one enumeration of those syntheses and one read of each
  one's links annotation, at most 5 at a time.
- **A synthesis the check cannot judge is reported, not passed over.** One whose links payload does not
  decode is listed as not checked, and one whose object is gone is skipped. Any other failed read fails
  the call with nothing deleted: a failed read is never "no referrers".
- An artifact that points at this one only through a relationship, and a non-synthesis artifact that lists
  it as a source, are not detected. The response states that gap.
- Lifecycle `status` plays no part in selecting referrers. An archived synthesis is not checked, because
  archiving marks it as out of use; `check_synthesis_freshness` leaves it out for the same reason.
- No foreign-namespace identifier ever appears in a warning or among the unchecked referrers.

**Preconditions**

- `artifact_id` is a full own-namespace key, as the write and read tools return it.
- The caller has already surfaced the consequences to a human, or is acting on explicit human
  instruction — the confirmation gate is the tool's only protection and it cannot distinguish an
  agent's `True` from a user's.
- A caller that needs archived syntheses, relationships or non-synthesis sources checked looks for them
  itself, before the deletion.

**Postconditions**

- On success, returns `{"artifact_id": str, "deleted": True}`. The response also carries:
  - `"referrers"`, the ids of the syntheses found, and `"warning_message"`, in the terms of a permanent
    action and stronger than `archive_artifact`'s, when any was found;
  - `"unchecked_referrers"`, the ids of the syntheses whose links could not be read, when there is any.
- Every response returned after the referrer check completed, an error included, carries
  `"referrer_check_scope"`: a fixed sentence saying that only own-namespace, non-archived syntheses that
  list the artifact as a source were checked, and that relationships and non-synthesis sources were not.
- On success both stores are clean: no S3 object, and with it no annotation, and no vector.
- On `delete_vectors_failed` nothing was deleted from either store.
- On `partial_delete` the S3 object remains and is discoverable by `reconcile_index`.
- Every failure response after the vector deletion has been attempted carries `vectors_deleted`
  (bool). The error code still names what the caller must act on — a credential failure stays
  `credential_error` — so `vectors_deleted` is the only thing distinguishing "the vectors are gone
  and the S3 object still stands" from a delete that never started. Without it a caller cannot tell
  a half-deleted artifact (unsearchable but not destroyed, and repairable by `reconcile_index`) from
  one left completely intact. It describes the state of the vector side, not a count of what was
  removed: an artifact that had no vectors at all — a never-indexed partial write — reaches the S3
  delete with the same clean vector side as one whose vectors were just deleted, so it reports
  `True` as well, because `False` there would claim vectors are still present when there are none.
