---
type: Contract
id: arkeology.tools.archive
title: arkeology.tools.archive
description: The archive_artifact MCP tool — marks an own-namespace artifact archived in its object and every one of its vectors, carrying content, every other metadata key and every carried annotation unchanged through the re-PUT cycle it shares with set_artifact_status, and warns about the syntheses that cite it.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p3-t11-archive-artifact.md
    title: T11 — Archive Artifact Tool
    last_modified: 2026-11-09T12:01:40Z
  - resource: docs/specs/p12-t50-referenced-by-warning.md
    title: T50 — Unified Own-Scope referenced_by Warning on Delete + Archive
    last_modified: 2026-11-15T16:04:49Z
  - resource: docs/specs/p12-t60-narrow-reverse-lookup-warning.md
    title: T60 — Narrow the Delete/Archive Reverse-Lookup Warning to source_artifacts Only
    last_modified: 2026-11-15T20:28:28Z
  - resource: docs/architecture-decisions/adr-2026-07-03-annotation-backed-link-storage.md
    title: Annotation-Backed Durable Storage for Mutable Link Fields (commit_refs + references)
    last_modified: 2026-11-15T19:56:23Z
  - resource: docs/specs/p3-t15-partial-write-failure-log.md
    title: T15 — Partial Write Failure Log
    last_modified: 2026-11-12T21:20:24Z
  - resource: .docs/reviews/architecture-review-2026-11-10-arkeology.md
    title: Architecture review — Arkeology (whole design record)
    last_modified: 2026-11-10T11:21:17Z
  - resource: docs/architecture-decisions/adr-2026-05-29-aws-backend-selection.md
    title: AWS S3 + S3 Vectors + Bedrock as the Storage and Embedding Backend
    last_modified: 2026-12-16T09:40:02Z
  - resource: docs/specs/p15-t92-numbered-vector-keys.md
    title: T92 — Numbered Vector Keys and Per-Artifact Vector Access by Key
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p1-t3-aws-client-layer.md
    title: T3 — AWS Client Layer
    last_modified: 2026-12-16T09:42:42Z
  - resource: docs/specs/p15-t76-archived-boolean.md
    title: T76 — Archive Marker status → archived (bool)
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t77-open-type-list.md
    title: T77 — Open Type List
    last_modified: 2026-11-15T19:58:25Z
  - resource: docs/specs/p15-t79-provenance.md
    title: "T79 — Provenance: generated / revised; Drop date, author_role, timestamp"
    last_modified: 2026-12-22T14:46:52Z
  - resource: docs/specs/p15-t80-revision-history.md
    title: "T80 — Revision-History Annotation + Shared Compare-and-Swap Append Helper"
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t81-lifecycle-status-in-force.md
    title: T81 — OKF Lifecycle status and the In-Force Default View
    last_modified: 2026-12-22T13:29:49Z
  - resource: docs/specs/p15-t82-lifecycle-change.md
    title: T82 — Change Lifecycle status Without Re-Embedding
    last_modified: 2026-12-22T21:05:46Z
  - resource: docs/specs/p15-t83-verified.md
    title: "T83 — verified Annotation, add_artifact_verification, and the \"Unverified Since Revised\" Flag"
    last_modified: 2026-12-15T11:27:43Z
  - resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/contracts/data/s3.artifact.md
    title: s3.artifact
    last_modified: 2026-12-22T21:27:35Z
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

# arkeology.tools.archive

## Scope

The reversible retirement boundary. Archiving takes an artifact out of default listings and searches
without destroying it; `purge_archived` is what later makes it permanent. It owns the archive marker and
nothing else: the lifecycle `status` belongs to `set_artifact_status`.

## Symbols

### archive_artifact

```python
async def archive_artifact(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface | None = None,
    artifact_id: str,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`.

- `access_denied` — `artifact_id` is not in the server's own write prefix. Returned before any storage
  call. A foreign artifact can never be archived.
- `not_found` — no object exists at `artifact_id`, or it was deleted while the call ran, before any
  object write of this call had landed. Nothing was written and no failure-log entry is appended.
- `corrupt_metadata` — a carried annotation is unreadable, and nothing was written. The message names the
  annotation and never carries its payload.
- `conflict` — every attempt of the bounded compare-and-swap cycle had its object write refused. Nothing
  this call wrote is durable and no failure-log entry is appended.
- `partial_write` — an object write of this call landed, and a later step failed for any cause but the two
  below: the annotation restore, the vector update, or the retry cycle running out; or a later attempt
  that failed to read, or that found the object gone or a carried annotation unreadable. Carries
  `failure_logged`.
- `annotation_unavailable` — the annotation store is unavailable or access to it is denied, on the
  referrer check, on the read of the carried annotations or on their restore. The response carries
  `failure_logged` when, and only when, an object write of this call had landed.
- `credential_error` — an AWS call raised `CredentialError`, on any attempt or in the referrer check. It
  carries `failure_logged` on the same terms.
- `internal_error` — any otherwise unhandled exception raised while nothing this call wrote is durable, a
  failed read of the referrer check included.

**Invariants**

- Own namespace only, tested via `startswith(scope + "/")`. A foreign artifact is refused whatever its
  tier or visibility.
- **The archive marker is set in both stores**: `archived` becomes true in the object metadata and in
  every one of the artifact's vectors. An artifact with no vector is archived in its object alone.
- **Nothing else changes.** The content bytes and every other object-metadata key are written back exactly
  as read, `generated`, `revised`, `last_edited_ulid` and the lifecycle `status` included, and so is every
  other vector-metadata key. The reserved `ETag` entry is never written. No legacy key is translated or
  removed.
- **An archive is not a revision.** It adds no entry to the revision history or to the verifications, and
  moves neither `revised` nor `last_edited_ulid`. An update's `if_match` does not detect it.
- No Bedrock call is made. Each vector is put back with its stored embedding.
- **The object write wipes the object's annotations, so every member of the carried set
  (`s3-annotations.artifact`) is read before it and restored after it**, in the set's order and
  conditional on the ETag that object write returned. A member that was absent stays absent. This tool
  names no member individually, so an annotation added to the set is preserved here with no change to this
  tool.
- **The object write and the annotation restore share one bounded compare-and-swap cycle**, of
  `CAS_MAX_ATTEMPTS` attempts, and it is the cycle `set_artifact_status` uses. The object write is
  conditional on the ETag read in the same attempt, and a conflict from either write retries the whole
  cycle. Annotation values are carried from one attempt to the next by each member's own merge rule,
  because a later read may follow this call's own wipe.
- The residuals accepted in `s3-annotations.artifact` apply unmitigated. A process death between the
  object write and the restore loses the artifact's whole annotation set.
- **The artifact's vectors are read by key**: one `GetVectors` over `{artifact_id}#0` to
  `{artifact_id}#99`, with data and metadata, after which exactly the keys it returned are put back in one
  `PutVectors`. The already-archived check reads them the same way. No `ListVectors` scan and no filtered
  query looks for them, not even when that read fails or returns nothing, so the cost does not grow with
  the index every team shares. The referrer check enumerates the own namespace's syntheses, which is not a
  lookup of this artifact, and this invariant does not cover it.
- **The code follows durability.** While nothing this call wrote is durable, each failure takes its own
  code and appends no failure-log entry. Once any attempt's object write has landed, **every** later
  failure appends an entry and returns `partial_write`, or `credential_error` / `annotation_unavailable`
  when that is the cause. No `corrupt_metadata`, `not_found`, `conflict` or `internal_error` follows an
  object write that landed, even when a later attempt's object write was the one refused. Without the entry
  `reconcile_index` would see a fully indexed artifact and never repair it. The object is never recreated
  when it is found gone.
- The entry's `failure_step` names the step that failed: `archive_cas_reread`, `annotation_read`,
  `archive_content_fetch`, `archive_reput`, `annotation_write` or `archive_vector_flip`. An object found
  gone on a retry's re-read is `archive_cas_reread`, and the retry cycle running out on the restore is
  `annotation_write`. Nothing branches on the value.
- **An artifact already archived in both stores is left as it is.** That needs the object's `archived` to
  read as true and every one of the artifact's vectors to hold the boolean `true`. Any other value in
  either place, a malformed one included, runs the full change, so repeating an interrupted call completes
  it.
- **The referrer check warns and never blocks because of what it finds.** It runs before the object write
  and covers own-namespace artifacts whose stored `type` is exactly `Synthesis`, whose `archived` is
  `false`, and which list this artifact among their `sources`. Targets are resolved by the one link-target
  resolver in `_scope.py`. The check is one enumeration of those syntheses and one read of each one's links
  annotation, at most 5 at a time.
- **A synthesis the check cannot judge is reported, not passed over.** One whose links payload does not
  decode is listed as not checked, and one whose object is gone is skipped. Any other failed read fails
  the call with nothing changed: a failed read is never "no referrers".
- An artifact that points at this one only through a relationship, and a non-synthesis artifact that lists
  it as a source, are not detected. The response states that gap.
- Lifecycle `status` plays no part in selecting referrers. An archived synthesis is not checked, because
  archiving marks it as out of use; `check_synthesis_freshness` leaves it out for the same reason.
- No foreign-namespace identifier ever appears in a warning or among the unchecked referrers.

**Preconditions**

- `artifact_id` is a full own-namespace key, as the write and read tools return it.
- A caller that needs archived syntheses, relationships or non-synthesis sources checked looks for them
  itself.

**Postconditions**

- On success, returns `{"artifact_id": str, "archived": True}`, and the object and every vector of the
  artifact are marked archived. The response also carries:
  - `"already_archived": True` when, and only when, both stores already held the marker. Nothing was
    written, and the referrer check was not run;
  - `"referrers"`, the ids of the syntheses found, and `"warning_message"`, in the terms of a reversible
    action, when any was found;
  - `"unchecked_referrers"`, the ids of the syntheses whose links could not be read, when there is any.
- Every response returned after the referrer check completed, an error included, carries
  `"referrer_check_scope"`: a fixed sentence saying that only own-namespace, non-archived syntheses that
  list the artifact as a source were checked, and that relationships and non-synthesis sources were not.
- The artifact is left out of the default listing, search and synthesis views. `read_artifact` still
  returns it by id.
- Every carried annotation reads back with the value it had.
- Every response returned as an error after an object write of this call landed carries
  `failure_logged: bool`: `true` when the failure-log entry was appended, `false` when the append itself
  failed. No other response carries it. On `true`, `reconcile_index` can complete the archive: it restores
  the annotations and rebuilds the vectors with the object's `archived`. On `false` no entry exists,
  `message` does not claim one was recorded, and `reconcile_index` cannot complete the archive from the
  log; the server's stderr ERROR record names the artifact and the failed step but holds none of the
  entry.
- The entry carries every non-empty carried annotation value under its annotation's name, and the
  preserved `last_edited_ulid`. The object write has cleared the annotations, so the entry is the only copy
  they can be restored from. An absent value means there is nothing to restore, never "clear the field".
