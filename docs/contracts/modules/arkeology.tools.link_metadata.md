---
type: Contract
id: arkeology.tools.link_metadata
title: arkeology.tools.link_metadata
description: The add_artifact_links MCP tool — the accretive backfill of commit references, sources and relationships onto existing own-namespace artifacts, merging into the durable annotations first and the bounded vector copy of commit_refs second, without re-embedding or touching content.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p12-t49-link-metadata.md
    title: T49 — link_metadata Tool (generalizes and supersedes link_commit)
    last_modified: 2026-11-15T20:28:28Z
  - resource: docs/specs/p12-t57-guard-coverage.md
    title: T57 — Guard Coverage in link_metadata.py and reconcile.py + Control-Character Validation Fix
    last_modified: 2026-11-15T20:36:28Z
  - resource: docs/specs/p12-t58-commit-refs-cap-references-removal.md
    title: T58 — commit_refs Vector-Metadata Cap (20) + references Vector-Metadata Removal + propose_commit_links Multi-Section Fix
    last_modified: 2026-12-22T22:42:24Z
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
  - resource: docs/specs/p12-t51-migration-reference-rewrite.md
    title: "T51 — Migration Frontmatter Reference Rewriting + arkeology:// Content Rewrite"
  - resource: .docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md
    title: "Architecture review — Arkeology, plan phases 9, 10 and 12"
  - resource: docs/specs/p15-t76-archived-boolean.md
    title: T76 — Archive Marker status → archived (bool)
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t78-create-update-split.md
    title: T78 — Split Writing into create_artifact / update_artifact; Drop overwrite
    last_modified: 2026-12-22T14:58:42Z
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
  - resource: docs/specs/p15-t86-per-source-freshness.md
    title: "T86 — Per-Source Freshness"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p15-t95-snippet-slimming.md
    title: "T95 — Snippet Slimming: Behaviour Stays in the Project, Mechanics Move to the Server"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/contracts/data/s3-annotations.artifact.md
    title: s3-annotations.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/data/s3vectors.artifact.md
    title: s3vectors.artifact
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/contracts/modules/arkeology.tools.write.md
    title: arkeology.tools.write
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/architecture-decisions/adr-2026-09-14-malformed-persisted-data-policy.md
    title: How Arkeology Treats Malformed and Ambiguous Persisted Data
    last_modified: 2026-11-15T19:56:23Z
generated:
  by: "axians-tech-writer/claude-opus-5"
  at: 2026-09-04T00:00:00Z
revised:
  by: "axians-architect/claude-sonnet-5-6"
  at: 2026-12-22T21:27:35Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-fable-5-2"
    at: 2026-11-15T21:22:34Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.tools.link_metadata

## Scope

The link-backfill boundary: the only way to add commit references, sources or relationships to an artifact
that already exists without a content write. It adds and never removes. An agent uses it to link its
session's artifacts to a commit, or to add by hand a link that a migration left unresolved. What each store
holds is the data contracts' matter and is not repeated here.

## Symbols

### add_artifact_links

```python
async def add_artifact_links(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface | None = None,
    artifact_ids: list[str],
    commit_refs: list[str] | None = None,
    sources: list[dict[str, Any]] | None = None,
    relationships: list[dict[str, Any]] | None = None,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`. A failure either
refuses the whole call before any artifact is touched, or is one artifact's failure and stops the call. The
second kind, the **stopping errors**, also carry the keys stated under Postconditions.

Refusing the whole call, with nothing written to any store:

- `validation_error` — returned when:
  - none of `commit_refs`, `sources` and `relationships` is supplied non-empty;
  - a `commit_refs` element is empty or whitespace-only, or contains a control character or a comma;
  - an entry of `sources` or `relationships` is invalid, on the terms `create_artifact` states
    (`arkeology.tools.write`). The message names the entry;
  - the supplied links alone, encoded, exceed the annotation payload limit;
  - the tool call passes a removed name. The message names the replacement: `references` →
    `relationships`; `source_artifacts` → `sources`. The server refuses these before dispatch, as it
    refuses a call to the tool name `link_metadata`, naming `add_artifact_links`.
- `credential_error` or `internal_error` — the lookup that completes a source's `last_modified` failed, for
  a credential fault or for any other cause, throttling included.

Stopping errors, each about one artifact:

- `validation_error` — the merged links exceed the annotation payload limit, or the vector metadata the call
  would write breaches a budget. Nothing was written for that artifact.
- `corrupt_metadata` — the artifact's stored `commit_refs` or `links` cannot be read, whichever fields the
  call supplies. The message names the annotation and never carries its payload. Nothing was written for
  that artifact.
- `annotation_unavailable` — the annotation store is unavailable or access to it is denied, on the read or
  on the write.
- `conflict` — a concurrent rewrite of the object defeated every attempt of the bounded compare-and-swap
  cycle.
- `internal_error` — a read of the artifact failed with a not-found whose cause the client cannot classify.
  It is not proof of deletion, so it is never a skip.

Ending the call at any point, with `"error"` and `"message"` only:

- `credential_error` — an AWS call raised `CredentialError`.
- `internal_error` — any otherwise unhandled exception.

**Invariants**

- Own namespace only, tested via `startswith(scope + "/")`. A foreign artifact is skipped whatever its tier
  or visibility.
- **Only link values are written.** The call makes no object PUT and no Bedrock call. The object's content,
  ETag and metadata stay as they were, `generated`, `revised`, `last_edited_ulid`, `archived` and `status`
  included.
- **A backfill is not a revision.** The revision history and the verifications are neither read nor
  written. A backfill never makes a citing synthesis look stale, and an update's `if_match` does not detect
  it.
- **The merge only adds.** Each supplied field is merged into the value read from its annotation, its only
  authority: existing entries first, unchanged, then each supplied entry whose merge key is not yet
  present. The keys are those of `merge_link_field` and `merge_links` (`s3-annotations.artifact`). Supplying an entry already stored, with other
  values on its other keys, changes nothing, so this tool cannot refresh a source's `last_modified`.
- **A call writes only the annotations it supplies values for.** A call with no `commit_refs` does not
  write or delete the commit references; a call with neither `sources` nor `relationships` does not write
  or delete the links annotation. So a call never removes, through a value it only read, what another
  writer added to the other one.
- Vector metadata is never read as the current value of a link, and a failed annotation read is never taken
  for an empty one.
- **Supplied sources get the two completions `create_artifact` states**, once per call and before any write.
  A bare id is expanded to the full key first, so a bare and a full-key spelling of one target are one
  entry. A missing `last_modified` is filled only on an entry the merge adds, never on a stored one, and a
  target that gives none is not reported. No link inside the artifact's content is rewritten.
- **Writes are ordered annotations first, vectors second.** The annotations receive the full, uncapped
  values.
- **Vector metadata is written only when the call supplies `commit_refs`**, and only its `commit_refs` key
  changes, to the capped window of the merged list. A call that supplies only sources or relationships
  writes no vector. Neither of those ever reaches vector metadata.
- **Each artifact's vectors are read by key**: one `GetVectors` over `{artifact_id}#0` to
  `{artifact_id}#99`, with data and metadata, after which exactly the keys it returned are put back in one
  `PutVectors`, each with its stored embedding. No `ListVectors` scan and no filtered query looks for them,
  not even when that read fails or returns nothing.
- **The read, the merge and the annotation writes share one bounded compare-and-swap cycle per artifact**, of
  `CAS_MAX_ATTEMPTS` attempts, conditional on the *object's* ETag. Every attempt reads again, merges the
  call's original values into what it read, and checks the size limits again before it writes. Each artifact
  retries independently of the others.
- The cycle detects a concurrent rewrite of the object, not a concurrent annotation write. The residuals
  accepted in `s3-annotations.artifact` § Concurrency apply unmitigated, and in each of them a call that
  reported success can leave a link missing. Two calls on one artifact at the same instant race when both
  change `commit_refs`, or when both change `sources` or `relationships`, which share one annotation. A
  caller that needs them serialised sequences its own calls.
- **A failed vector write is recorded, not rolled back.** The annotations are already correct and the vector
  copy is stale, so a failure-log entry is appended, whatever the cause, a credential fault included. Its
  `failure_step` is `put_vector`. The entry is what makes the repair happen: an artifact that still has vectors is invisible to the orphan
  scan. It carries the merged `commit_refs` in full, and the artifact's unchanged `last_edited_ulid`. It
  carries no links, because no vector copy of them exists to repair.
- Where several artifacts of one call fail with different errors, the returned error is decided
  deterministically, in `artifact_ids` order.

**Preconditions**

- `artifact_ids` are full own-namespace keys, as the write, read and proposal tools return them.
- Every supplied value applies to every artifact in `artifact_ids`.
- A caller has confirmed the commit references. No tool removes one.

**Postconditions**

- On success, returns `{"linked": int, "skipped": int}`, with `vector_write_failed` and `failure_logged`
  added when, and only when, a vector write failed. It carries no cursor: `propose_commit_links` returns it.
- Every artifact counted in `linked` has the merged values in its annotations and, when the call supplied
  `commit_refs`, in its vector copy. An artifact that already held every supplied value counts too.
- `skipped` counts, and the call continues past, an artifact that:
  - is outside the server's own write prefix;
  - has no indexed vector;
  - has vectors but no object: S3 answered that the object is gone, by a missing-key answer to an
    annotation read or a 404 from a read of the object itself, at the first read or on a retry. A deleted
    artifact cannot be linked and must not block the others.
- `vector_write_failed` lists the ids whose annotations were written and whose vector write then failed.
  They are counted in neither `linked` nor `skipped`. `failure_logged: bool` accompanies the list and no
  other response: `true` when every listed id's failure-log entry was appended, `false` when any append
  failed. On `false`, `message`, where there is one, does not claim the failure was recorded, and
  `reconcile_index` does not repair from the log an id whose entry is missing; the server's stderr ERROR
  record names that id and the failed step but holds none of the entry.
- **A stopping error names the failing artifact in `artifact_id` and the progress made in `linked_ids`**:
  every id whose annotation write completed, in `artifact_ids` order, an id whose vector write then failed
  included, because its links are durable. Those ids need not be sent again. The response also carries
  `linked` and `skipped`, and `vector_write_failed` with `failure_logged` when `linked_ids` holds such an
  id. Each of these keys except `artifact_id` is included only when non-empty or non-zero. For example, a
  `conflict` on the second of two ids after the first was linked returns `{"error": "conflict",
  "message": ..., "artifact_id": <the second id>, "linked_ids": [<the first id>], "linked": 1}`.
- Progress is never rolled back, whatever ends the call. An error that is not a stopping error does not
  report it. Repeating the call is always safe, because a value already stored is not added twice.
