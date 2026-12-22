---
type: Spec
id: p15-t92-numbered-vector-keys
title: T92 — Numbered Vector Keys and Per-Artifact Vector Access by Key
description: "Every vector of an artifact is keyed {artifact_id}#{n}, n = 0..k-1 in the document order of its embedded sections, with a single document vector at #0 when nothing is embeddable; EMBED_MAX_SECTIONS gets a maximum of 100, the GetVectors per-call limit, so one GetVectors over #0..#99 returns exactly the vectors one artifact holds. Delete, purge, the overwriting write's clean-up, the metadata rewrites and reconcile's re-index find an artifact's vectors that way, and multi-artifact metadata lookups read each id's #0. No per-artifact path scans the shared index or enumerates by filtered query, which a calibration on real AWS showed is not exhaustive. Heading-slug keys and their disambiguation are retired; the store migration (T90) re-keys existing vectors. Two further changes ride on the same keys: the application-level retry of an overwrite's orphan-vector delete is dropped (a failed delete goes to the failure log at once), and reconcile's check of a group at its bound reads {artifact_id}#0 by key and gives every failed and stuck_failures entry an error code. That reconcile part (R12) is built by task 96, after this task and T84."
tags: []
status: stable
okf_version: "0.2"
sources:
  - id: adr-aws-backend
    resource: docs/architecture-decisions/adr-2026-05-29-aws-backend-selection.md
    title: AWS S3 + S3 Vectors + Bedrock as the Storage and Embedding Backend
    last_modified: 2026-11-15T19:56:23Z
  - id: calibration-results
    resource: .docs/review-fixes/calibration-2026-11-12.md
    title: "Calibration: is a filtered, paged QueryVectors (ENHANCED) an exhaustive per-artifact lookup?"
  - id: calibration-test
    resource: tests/integration/test_calibration_enhanced_filtered_query.py
    title: Calibration test — filtered, paged QueryVectors on ENHANCED
  - id: calibration-test-getvectors
    resource: tests/integration/test_calibration_getvectors_mixed_keys.py
    title: Calibration test — GetVectors over a mix of present and missing keys (observed 2026-12-15)
  - id: aws-s3vectors-limits
    resource: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html
    title: Amazon S3 User Guide — S3 Vectors limitations and restrictions
  - id: aws-getvectors
    resource: https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_GetVectors.html
    title: Amazon S3 API Reference — GetVectors
  - id: requirements
    resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
  - id: vision
    resource: docs/planning-artifacts/vision.md
    title: "Arkeology — Persistent Artifact Memory"
    last_modified: 2026-11-09T09:27:45Z
  - id: spec-t5
    resource: docs/specs/p1-t5-startup-validation-sequence.md
    title: T5 — Startup Validation Sequence
    last_modified: 2026-11-15T19:44:03Z
  - id: spec-t15
    resource: docs/specs/p3-t15-partial-write-failure-log.md
    title: T15 — Partial Write Failure Log
    last_modified: 2026-11-12T21:20:24Z
  - id: spec-t76
    resource: docs/specs/p15-t76-archived-boolean.md
    title: T76 — Archive Marker status → archived (bool)
    last_modified: 2026-12-22T16:28:38Z
  - id: spec-t82
    resource: docs/specs/p15-t82-lifecycle-change.md
    title: T82 — Change Lifecycle status Without Re-Embedding
    last_modified: 2026-12-22T21:05:46Z
  - id: spec-t84
    resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - id: spec-t85
    resource: docs/specs/p15-t85-link-gate-withheld.md
    title: "T85 — Cross-Namespace Gate on sources and relationships, with the {withheld: n} Marker"
    last_modified: 2026-12-15T14:24:35Z
  - id: spec-t86
    resource: docs/specs/p15-t86-per-source-freshness.md
    title: T86 — Per-Source Freshness
    last_modified: 2026-12-22T22:42:24Z
  - id: spec-t87
    resource: docs/specs/p15-t87-supplied-ids.md
    title: T87 — Producer-Supplied id Becomes the Artifact Id
    last_modified: 2026-12-15T10:01:45Z
  - id: spec-t90
    resource: docs/specs/p15-t90-store-migration.md
    title: T90 — Store Migration Skill and Command
    last_modified: 2026-12-22T21:27:35Z
  - id: contract-s3vectors
    resource: docs/contracts/data/s3vectors.artifact.md
    title: s3vectors.artifact
    last_modified: 2026-12-22T21:27:35Z
  - id: contract-reconcile
    resource: docs/contracts/modules/arkeology.tools.reconcile.md
    title: arkeology.tools.reconcile
    last_modified: 2026-12-22T21:27:35Z
  - id: spec-p12-t62
    resource: docs/specs/p12-t62-bounded-reconcile-retry.md
    title: T62 — Bounded reconcile_index Failure-Log Retry + Fetch-and-Reindex Dedup
    last_modified: 2026-11-15T20:28:28Z
  - id: spec-p12-t67
    resource: docs/specs/p12-t67-orphan-vector-retry-and-selfheal.md
    title: T67 — Orphan-Vector Failure Logging + reconcile_index Self-Heal Repair
    last_modified: 2026-11-15T20:28:28Z
relationships:
  - to: adr-2026-05-29-aws-backend-selection
    type: implements
  - to: p15-t78-create-update-split
    type: builds_on
  - to: p15-t82-lifecycle-change
    type: builds_on
  - to: p15-t84-sources-relationships
    type: builds_on
  - to: p15-t85-link-gate-withheld
    type: builds_on
  - to: p15-t86-per-source-freshness
    type: builds_on
generated:
  by: "axians-architect/claude-opus-5-5"
  at: 2026-11-12T13:11:40Z
revised:
  by: "axians-architect/claude-sonnet-5-6"
  at: 2026-12-22T22:42:24Z
verified:
  - by: "human:mlnrt"
    at: 2026-12-15T14:56:37Z
  - by: "axians-architect/claude-fable-5-2"
    at: 2026-12-15T15:56:06Z
  - by: "axians-architect/claude-opus-5-5"
    at: 2026-12-16T09:42:06Z
  - by: "axians-architect/claude-sonnet-5-5"
    at: 2026-12-17T09:34:01Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:48Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T22:44:04Z
---

# T92 — Numbered Vector Keys and Per-Artifact Vector Access by Key

## TL;DR

Each vector of an artifact is keyed `{artifact_id}#{n}` — its section's position among the
embedded sections — and an artifact never holds more than 100, so one `GetVectors` over `#0..#99`
returns exactly the vectors it holds, whatever the size of the index every team shares. Every path
that works on one artifact's vectors, and every lookup of several artifacts' metadata, then reads
by key: no per-artifact path scans the index or enumerates by filtered query, which real AWS showed
silently drops vectors. Developer agents and operators get single-artifact work whose cost and
correctness do not depend on other teams' areas (NFR-17, AC-88).

Two further changes use the same keys. A failed orphan-vector delete is no longer retried in
application code: it goes to the failure log at once (R6). And reconcile's check of a failure-log group
at its bound reads `{artifact_id}#0` by key, with an `error` code on every `failed` and
`stuck_failures` entry (R12). The reconcile part, R12, is built by task 96 after this task and T84; it
is not part of task 92.

## 1. Problem Statement

Delete, purge, an overwriting write's clean-up, archive, the lifecycle change, the link backfill,
reconcile's re-index, the freshness check, the cross-namespace link gate and the import candidate check
all need either every vector of one artifact or one artifact's metadata. Today each finds them with
a `ListVectors` scan of the whole shared index, filtered in memory. At the documented target —
dozens of teams of up to low thousands of artifacts each (`vision.md` § Operating Context), about
240,000 vectors — that is at least 240 sequential pages, about a minute, per lookup.

A filtered `QueryVectors` paged to completion was measured on real AWS on 2026-11-12
(`.docs/review-fixes/calibration-2026-11-12.md`), with each query sent in `queryMode` `ENHANCED`,
which AWS documents as running the query with pre-filtering exactly as an `ENHANCED` index does.
The index itself was left in `CLASSIC` mode, so the filtered query was not measured on an index in `ENHANCED`
mode, and this spec claims no such measurement. The query is complete only for artifacts of 10
or fewer vectors. Above that it returned 48–86% of an artifact's vectors — 190 or 213 of 300 for the
large one — with well-formed pages, no error, and no continuation token after the last page, so
nothing tells the caller that vectors are missing. A delete or an update's clean-up built on it
would leave vectors behind silently. An `$in` filter of 100 real artifact ids was also rejected:
AWS's error message limits a filter to 10,240 bytes. The two rejections are consistent with AWS
counting the filter's JSON as sent, which would fit about 93 ids, but that counting is not
confirmed.

Keys, by contrast, can be read exactly. `GetVectors` takes up to 100 keys per call. In the same
calibration it returned every key of a request whose keys all existed, and nothing, with no error,
for a request whose keys had all been deleted. A request mixing present and missing keys — what a
read of `#0..#99` over an artifact of fewer vectors is — was not made then, and AWS documents neither
case. It was observed on 2026-12-15, on an index in `ENHANCED` mode, by
`tests/integration/test_calibration_getvectors_mixed_keys.py` (R4, Testing Approach step 1): one
`GetVectors` over `#0..#99` of an artifact holding `#0..#4` returned exactly those five keys. Making the key
set of an artifact known —
numbered slots under a fixed ceiling — turns every per-artifact lookup into one such read. The
operator ruled on 2026-11-12: "Agree with option B and have it put in place together in phase 15."

The `ENHANCED` index requirement (startup check 5, `p1-t5-startup-validation-sequence` R12) is not
changed by this spec. It stays for scoped-search recall and for the store-shape check 9: under
`CLASSIC`, scoped lookups lost vectors even for small artifacts (16 of 21 with 10 or fewer vectors
were incomplete).

Ten earlier specs state rules this spec replaces, and where they disagree with it, this spec holds:

- `p2-t6-artifact-model` R8 — `section_slug` as the suffix of a vector key: no key takes a heading
  slug (R3).
- `p2-t7-write-artifact` R9 and R15 — heading-slug section keys, the document vector at the bare
  `artifact_id`, and the overwrite clean-up by a `list_vectors_by_metadata` lookup: numbered keys
  (R1) and the clean-up by key (R6).
- `p3-t11-archive-artifact` R5, `p12-t49-link-metadata` R3 — finding the vectors to re-put with
  `list_vectors_by_metadata`: the read by key (R7).
- `p3-t12-delete-artifact` R5, `p3-t13-purge-archived` R6 — finding the vectors to delete with
  `list_vectors_by_metadata`: the read by key, deleting only what it returned (R5).
- `p5-t22-synthesis-freshness-check` R7 and `p12-t61-migration-self-heal` R1 — a source's or a
  candidate's vectors looked up with `list_vectors_by_metadata`: its `#0` read by key (R9).
- `p8-t28-section-caps` R6 — `EMBED_MAX_SECTIONS` valid from 1 with no maximum: at most 100 (R2).
- `p12-t67-orphan-vector-retry-and-selfheal` R6 — the `list_vectors_by_metadata` read that computes
  an overwrite's leftover keys: R6's read of `#k..#99`, whose failure is handled as that rule
  handles a failed read.

Every rule below except R12 is P1: the vector key, the by-key read and the paths built on it ship
together, or an artifact written under one scheme is invisible to paths reading the other. R12 uses
the by-key read this task builds and is built by task 96, after this task and T84.

## 2. Rules — The vector key

### R1 — Each vector is keyed `{artifact_id}#{n}`, numbered from 0 in the document order of the embedded sections; an artifact with nothing to embed has one document vector at `#0`

WHEN the system writes an artifact's vectors THE SYSTEM SHALL key each section vector
`{artifact_id}#{n}`, where `n` is the section's position, from 0, among the sections that survive
the shared section pipeline (minimum length, section cap, truncation), in document order; and WHEN
no section survives — no `##` section, or every one filtered out — THE SYSTEM SHALL key the single
document-level vector `{artifact_id}#0`. `n` is written in decimal with no padding and no sign. No
key is ever derived from heading text, and no vector is ever keyed by the bare `artifact_id`.

Every indexed artifact therefore holds `#0`, and every vector of an artifact carries the same
artifact-level metadata (`s3vectors.artifact` § Storage Shape). The numbering carries no meaning
beyond that: nothing reads a section from its key, so an artifact the store migration re-keyed
keeps the migration's numbering until its next update or re-index (T90 R44).

**Example**

- Given content with sections "Summary", "Details" and "Notes", each long enough to embed, when it is
  created, then its vector keys are exactly `{id}#0`, `{id}#1` and `{id}#2`, in that order, and
  `sections_indexed` is 3.
- Given content with no `##` section, when it is created, then its one vector key is `{id}#0`.
- Given two sections both headed "Notes", when the artifact is created, then their keys are `#0` and
  `#1`, and neither vector overwrites the other.

Source: adr-2026-05-29-aws-backend-selection; FR-01; the numbered-key ruling (Operator, 2026-11-12)

### R2 — `EMBED_MAX_SECTIONS` accepts at most 100, checked at startup like its existing range; the default stays 20

WHEN `EMBED_MAX_SECTIONS` is set above 100 THE SYSTEM SHALL refuse to start, through the same
settings validation that already refuses a value below 1, with a message naming the variable and
its maximum. The default stays 20. `arkeology-migrate-store` loads settings exactly as the server
does (T90 R2), so it refuses the same value.

**Why (The ceiling is the `GetVectors` per-call limit):** 100 slots, `#0..#99`, are exactly one
`GetVectors` call, so reading every vector one artifact can hold costs one request.

**Example**

- Given `EMBED_MAX_SECTIONS=101`, when the server starts, then it exits before serving requests and
  the message names `EMBED_MAX_SECTIONS` and 100; with `EMBED_MAX_SECTIONS=100` it starts.

Source: FR-01, FR-07, NFR-03; https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html; the numbered-key ruling (Operator, 2026-11-12)

### R3 — Heading-slug keys and their disambiguation are retired

THE SYSTEM SHALL derive no vector key from a section heading: the heading-slug suffix and the
disambiguation of colliding slugs are removed from the write path and from reconcile. Vector
metadata carries no section heading, and the only code that parses a vector key — reconcile's split
of a key to recover its artifact id (T87 R9) — splits on the last `#` (`rsplit("#", 1)`) and not
the first, and reads the same artifact id from a numbered key. A key's suffix is now always `#`
and decimal digits, while `file_extension` may itself contain a `#` (T87 checks only its leading
`.`), so only a split on the last `#` gives an id such as `ns/spec-a-1f2e3d4c.md#draft` whole. No
validation is added. Nothing that a reader sees changes.

**Example**

- Given an artifact whose id is `ns/spec-a-1f2e3d4c.md#draft`, when reconcile's sweep reads its
  vector at `ns/spec-a-1f2e3d4c.md#draft#2`, then it attributes the vector to
  `ns/spec-a-1f2e3d4c.md#draft`.

Source: the numbered-key ruling (Operator, 2026-11-12)

## 3. Rules — Every vector of one artifact

### R4 — All of one artifact's vectors are read with one `GetVectors` over `#0..#99`, which returns exactly the keys present

WHEN a path needs every vector of one artifact THE SYSTEM SHALL read them with one `GetVectors`
over the 100 keys `{artifact_id}#0` to `{artifact_id}#99`, asking for each vector's data only when
the path uses it — its metadata always comes back — and SHALL treat the keys it returns as the
artifact's complete vector set. It makes no `ListVectors` call, no `QueryVectors` call and no
embedding call for that purpose. A set the read returns without `#0` is still the complete set: the
returned keys are the set, and the lookups of R9, which read `#0` only, see no indexed vector.

If the mixed request does not return exactly the stored keys, stop and return to the operator.

**Why (Exact, and independent of index size):** a read by key either returns a stored vector or
does not; there is no recall to trust. The range is always the full 100 slots, never the live
`EMBED_MAX_SECTIONS`: an artifact written under a higher setting keeps its vectors above a lowered
one, and a range derived from the setting would miss them. That `GetVectors` returns the keys that
exist and omits the others without failing the call was observed on 2026-11-12 only for requests
whose keys were all present or all missing, and AWS does not document it. The mixed request was
observed on 2026-12-15, on an index in `ENHANCED` mode (dimension 1024, `float32`, cosine):
`GetVectors` over `#0..#99` of an artifact holding `#0..#4` answered with status 200 and exactly the
five stored keys, each with its metadata, no entry for an absent key and no error. The same request
over an artifact with no vectors at all returned an empty list, again without an error. The
observation is repeated by hand before a release (Testing Approach, Gates run by hand before a release), so a later change in
AWS's behaviour reaches the operator instead of failing a delete. The two other ways to find an
artifact's vectors, a scan and a filtered query, are both in the Never list below, which is why the
choice is the operator's.

**Example**

- Given an artifact holding `#0..#4` in an index of 100,000 other vectors, when its vectors are read,
  then one `GetVectors` call is made with exactly the keys `#0..#99`, it returns exactly `#0..#4`,
  and no `ListVectors` or `QueryVectors` call is made.

Source: adr-2026-05-29-aws-backend-selection; NFR-17; https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_GetVectors.html; calibration of 2026-11-12; the mixed-key observation of 2026-12-15 (`tests/integration/test_calibration_getvectors_mixed_keys.py`)

### R5 — Delete and purge delete only the keys that read returned, and make no delete call when it returned none

WHEN `delete_artifact` deletes an artifact's vectors, or `purge_archived` deletes each purged or
cascade-deleted artifact's vectors, THE SYSTEM SHALL read them by R4 and delete exactly the keys that
read returned, in one `DeleteVectors` call; WHEN it returned no key THE SYSTEM SHALL make no
`DeleteVectors` call. Ordering, error codes and the `vectors_deleted` field are unchanged
(`arkeology.tools.delete`): a failed read returns its existing error before anything is deleted.

**Why:** deleting only what was read leaves nothing that depends on how `DeleteVectors` treats a
key that does not exist, which AWS does not document.

**Example**

- Given an own-namespace artifact holding `#0..#2`, when it is deleted with `confirm=True`, then one
  `DeleteVectors` call carries exactly `#0`, `#1` and `#2`, and a `GetVectors` over `#0..#99`
  afterwards returns nothing.
- Given an artifact with no vector — a never-indexed partial write — when it is deleted, then no
  `DeleteVectors` call is made and the S3 object is deleted.

Source: FR-20, FR-21, FR-22; the numbered-key ruling (Operator, 2026-11-12)

### R6 — An overwriting write puts `#0..#k-1`, then reads `#k..#99` and deletes what that read returned; a create makes no clean-up read

WHEN an overwriting write (`update_artifact`, and `update_artifacts` per entry) has put its `k`
vectors at `#0..#k-1` THE SYSTEM SHALL read the keys `#k..#99` by `GetVectors` and delete the keys
that read returned, once and off the event loop. WHEN that delete fails THE SYSTEM SHALL NOT retry
it in application code, and SHALL write the failure-log entry at once, whose `orphan_keys` are those
numbered keys, without changing the write's success response
(`p12-t67-orphan-vector-retry-and-selfheal` R2 to R5). WHEN a create writes an artifact THE SYSTEM
SHALL make no clean-up read. WHEN an update puts exactly 100 vectors, `k` is 100, `#100..#99` is
empty, and THE SYSTEM SHALL make no clean-up read either. The new version's puts replace the
previous version's vectors at the same slots in place, so the artifact is never without vectors
between the two versions.

**Example**

- Given an artifact indexed with 30 sections (`#0..#29`, written with `EMBED_MAX_SECTIONS` 30), when
  it is updated to content with 10 sections, then afterwards a `GetVectors` over `#0..#99` returns
  exactly `#0..#9`, each carrying the new version's metadata.
- Given the same update whose delete fails, when the update returns, then `delete_vectors` was
  called once, it reports success as today, and a failure-log entry lists `orphan_keys`
  `#10..#29`.
- Given an update that embeds 100 sections, when it finishes, then no clean-up read was made, and a
  `GetVectors` over `#0..#99` returns exactly `#0..#99`.

Source: FR-01, FR-75, NFR-06, NFR-13; `p12-t67-orphan-vector-retry-and-selfheal` R2 to R5; the numbered-key ruling (Operator, 2026-11-12)

### R7 — A metadata rewrite reads the artifact's vectors with data and metadata by R4, then re-puts each returned key with its embedding unchanged

WHEN `archive_artifact` checks whether an artifact is already archived or flips it, `set_artifact_status`
changes its lifecycle status (T82), or `add_artifact_links` rewrites its `commit_refs` vector copy
(T84), THE SYSTEM SHALL read the artifact's vectors with data and metadata by R4 and re-put each key
that read returned, under the same key, with its embedding unchanged and the new metadata, in one
`PutVectors` call. An artifact whose read returns no key is handled as each tool handles an artifact
with no indexed vector today — for `add_artifact_links`, it is counted in `skipped`.

**Example**

- Given an artifact holding `#0..#3`, when it is archived, then one `GetVectors` over `#0..#99` with
  data is made, one `PutVectors` re-puts exactly `#0..#3` with their stored embeddings, and no
  embedding call is made.

Source: FR-05, FR-53, FR-68; the numbered-key ruling (Operator, 2026-11-12)

### R8 — Reconcile's re-index puts `#0..#k-1` and prunes from a read of `#k..#99`; its orphan-cleanup replay reads the recorded keys by key

WHEN `reconcile_index` re-indexes an artifact THE SYSTEM SHALL write its rebuilt vectors at
`#0..#k-1`, then read `#k..#99` with metadata by `GetVectors`, and apply the existing prune rule to
the keys that read returned: a key whose vector carries a strictly newer `last_edited_ulid` than the
object's current one is spared, and every other returned key is deleted, with a failed delete
recorded as today (`arkeology.tools.reconcile`). WHEN it replays an orphan-cleanup entry THE SYSTEM
SHALL read the recorded `orphan_keys` with metadata by `GetVectors`, apply the existing token test to
the keys that read returned, and treat a recorded key it did not return as already gone — nothing is
deleted for it.

Reconcile's own-namespace sweep — the one whole-index enumeration its orphan scan, dangling-vector
prune and T76's `archived` repair work from — stays one per run, so its number does not grow with
how many artifacts the run repairs.

**Why (A legacy key needs no special case):** an orphan-cleanup entry naming heading-slug keys can
still reach this release. This release never reads an old log itself (T15 R10), but an operator
who follows that rule's one-time action appends an old log's lines to this release's log by hand,
and the store migration's first step empties only the failure log of the server that runs it
(T90 R3), so another engineer's old log may still hold such an entry. The migration re-keyed every
vector of the artifact, the stale ones such an entry names included, so the replay finds its keys
gone and resolves with nothing deleted. Those stale vectors stay searchable, at numbered keys, until
the artifact's next update or re-index removes them.

**Example**

- Given an artifact holding `#0..#5` whose content now yields 3 sections, when it is re-indexed, then
  `#0..#2` carry the rebuilt vectors and `#3..#5` are deleted.
- Given an orphan-cleanup entry recording `#4` and `#5`, of which only `#5` still exists with an older
  token, when it is replayed, then only `#5` is deleted and the entry resolves.

Source: FR-17; the numbered-key ruling (Operator, 2026-11-12); stale vectors re-keyed, not deleted (Operator, 2026-11-12)

### R12 — A group at its bound is checked by one `head_object` and one `GetVectors` of `{artifact_id}#0`, and is resolved as obsolete or superseded, else reported in `stuck_failures`; every `failed` and `stuck_failures` entry carries `error`

**Built by task 96, not by task 92.** This task builds the by-key read the rule uses (R9); the rule
itself, with its tests, comes after this task and T84, whose `links` it re-applies.

WHEN `reconcile_index` meets a failure-log group of either kind (`p12-t67-orphan-vector-retry-and-selfheal`
R10) whose `reconcile_attempts` has reached `CAS_MAX_ATTEMPTS`, THE SYSTEM SHALL build
`p12-t62-bounded-reconcile-retry` R2 and R5, and the check of a group at its bound that
`arkeology.tools.reconcile` § reconcile_index states, as those state them, with `links` where they say
`references`. This rule adds only these deltas:

- The check's read of `{artifact_id}#0` is one `GetVectors` by key with metadata, which exists once R1
  numbers the vectors; with the one `head_object` it is all the check does: no embedding call, no
  vector put, never a scan (R11).
- A superseded group's saved annotations that are re-applied are every member of the carried set its
  entries recorded, each by its own restore rule, never clearing one: `commit_refs` and `links` by the
  union of T84 R22's merge keys, and `revision_history` and `verified` by the ordered union of T80
  R13 and T83 R5. They are written in the carried set's order with `revision_history` last (T82 R10).
  The `links` are those of the group's tokenless members, by T84 R26's token rule: a tokened member's
  copy never counts here, because its token is the ulid of its own failed write and the superseding
  write's is later. Pruning the group discards the only copy of a history entry or a verification
  that a later write could not have recorded, so none of them is left out.
- When that annotation read or write fails, the group is not pruned: it is reported in
  `stuck_failures` with that failure's code as `error`, its counter and its recorded `reconcile_error`
  unchanged, and checked again on the next run (`p12-t62-bounded-reconcile-retry` R2).
- A rebuild or repair that fails an artifact for an unreadable stored `archived`, `generated`,
  `revised` or `status` (T76 R18 and R19, T79 R14, T81 R17), or for a vector at a key written by an
  earlier release (T76 R19), carries `error: "corrupt_metadata"`, and the earlier-key `reason` still
  names `arkeology-migrate-store`. Neither counts toward the bound: the failure precedes any
  embedding call, so a retry costs one read, and the first run after the value is repaired or the
  store migrated resolves it. A counted failure would leave the group at its bound, never attempted
  again, after the repair (Operator, 2026-12-22).

**Example**

- Given a group at its bound that recorded fifteen `commit_refs`, and a later successful update of
  its artifact that left the `commit_refs` annotation empty, when `reconcile_index` runs, then one
  `head_object` and one `GetVectors` of `ns/x.md#0` are made, the annotation holds all fifteen, the
  group is pruned and reported with `failure_log_superseded`, and no embedding call and no vector
  put is made.

**Why:** `p12-t62-bounded-reconcile-retry` R2 reads `{artifact_id}#0` by key, and that key exists
only once this task numbers the vectors. The shipped code has neither half of `p12-t62`:

- A group at its bound goes straight to `stuck_failures`: no `head_object`, no `GetVectors`, no
  `failure_log_superseded` outcome, and no `error` on any entry.
- It counts every failure that is not a credential error toward the bound, a throttle and an
  `annotation_unavailable` failure included, and records no `reconcile_error`. `p12-t62` R5 states
  that only a counting code increments the counter and is recorded, and the contract names
  `validation_error` as that code.

A throttled replay would therefore stop being retried after three runs, which is what the counting
rule exists to prevent. The rule restates only the deltas so that `p12-t62`, the contract and this
spec do not each hold a copy of the check, and a copy cannot lose a clause. It runs after T84, whose
`links` replace `references`, and after this task's numbering.

Source: FR-17; `p12-t62-bounded-reconcile-retry` R2, R5; `arkeology.tools.reconcile` § reconcile_index; T84 R22, R26; the numbered-key ruling (Operator, 2026-11-12)

## 4. Rules — Metadata of many artifacts

### R9 — A metadata lookup over several artifacts reads each id's `#0` by `GetVectors`, up to 100 ids per call; an id whose `#0` is not returned has no indexed vector

WHEN the system looks up artifact-level metadata for a set of artifact ids — the freshness check's
batched source lookup (T86 R2), the cross-namespace link gate and its baseline fill
(`resolve_readable_targets`, T84, T85), the store migration's foreign source lookup (T90 R20) and
`migrate_artifacts`' per-candidate indexing check — THE SYSTEM SHALL read `{id}#0` for each id by
`GetVectors`, at most 100 ids per call, without data, and SHALL treat an id whose `#0` is not
returned as having no indexed vector. An empty set makes no call. Every result still passes the
cross-namespace gate in `_scope.py` exactly as before.

**Why:** every indexed artifact holds `#0` and every one of its vectors carries the same
artifact-level metadata (R1), so one key per id answers. This replaces the `$in` lookups by
`artifact_id`, each of which costs a whole-index scan today, and which a filter of 10,240 bytes
would cap below 100 ids.

**Example**

- Given 250 source ids, when the freshness check resolves them, then three `GetVectors` calls carry
  100, 100 and 50 keys, each of the form `{id}#0`, and no `ListVectors` call is made.

Source: FR-10, FR-20, FR-26; the numbered-key ruling (Operator, 2026-11-12)

### R10 — Until another team migrates its store, a cross-namespace key lookup finds no `#0` for its artifacts, and each caller handles them as having no vector

WHILE another team's store still holds vectors under the earlier release's keys THE SYSTEM SHALL
treat that team's artifacts, in every by-key lookup, as having no indexed vector:

- the freshness check reports a source among them as missing (T86 R3);
- the link gate withholds an entry pointing at one, counted in the `{withheld: n}` marker (T85 R5);
- the store migration gives a converted source among them no `last_modified` (T90 R20).

The first two effects end once that team runs the store migration. The third does not: the store
migration never touches an artifact it has already migrated, so a synthesis migrated before its
source's team keeps that source without a baseline — reported `unchecked` with reason `no_baseline`
by the freshness check — until the synthesis is updated with the entry re-supplied. The store
migration lists each such source in its report (T90 R48).

Own-namespace lookups are unaffected: an upgraded server does not start until its own namespace is migrated
(T90 check 9). How that team's artifacts appear in search and listings is unchanged by this spec
(T90 R6).

**Example**

- Given a synthesis citing a tier-3 `shared` artifact of a team still on the earlier release, when
  the freshness check runs, then that source is reported missing; after that team migrates, the same
  check reports it fresh or stale as its timestamps say.
- Given a team that migrated first, whose synthesis cites another team's shared artifact, when that
  other team migrates a week later, then the freshness check still reports that source `unchecked`
  with `no_baseline`.

Source: FR-10, FR-20, FR-74; T85 R5, T86 R3, T86 R9, T90 R6; the numbered-key ruling (Operator, 2026-11-12)

## 5. Rules — What stays a query or a scan

### R11 — No per-artifact path uses a whole-index scan or a filtered query to enumerate vectors; similarity search, check 9 and whole-namespace enumerations keep theirs

THE SYSTEM SHALL use no `ListVectors` scan and no filtered `QueryVectors` to find one artifact's
vectors or one artifact's metadata. Filtered `QueryVectors` stays for similarity search, synthesis
preparation and check 9's existence probe. The whole-namespace enumerations — listing, purge's two
discovery steps, the freshness check's synthesis enumeration, the commit-link proposal, the
delete and archive referrer check, and reconcile's per-run sweep — keep the `ListVectors` scan,
which is a separate decision (`adr-2026-05-29-aws-backend-selection` § Consequences).

**Why (Check 9 needs one vector, not all):** check 9 asks whether any own-namespace vector lacks
`archived`, and needs one hit. In the calibration every lookup with matches, sent with `queryMode`
`ENHANCED`, returned at least one vector, though above 10 matches not all of them; that index was
left in `CLASSIC` mode, so none of this was measured on an index in `ENHANCED` mode. It is the
completeness of an enumeration, not the existence of a hit, that the filtered query cannot provide.

Source: adr-2026-05-29-aws-backend-selection; calibration of 2026-11-12

## 6. Boundaries

**Always:**
- Read one artifact's vectors with one `GetVectors` over exactly `#0..#99`, and delete only keys a
  read returned.
- Put an overwrite's or a re-index's new vectors before reading and pruning the slots above them.
- Gate every foreign lookup through `_scope.py`; use `startswith(scope + "/")` for every namespace test.
- Keep every vector of an artifact on the same artifact-level metadata, written in one `PutVectors`
  call.

**Ask First:**
- Changing the key shape, its separator or the 100-slot ceiling. Every stored vector carries the
  key, and the store migration (T90) re-keys to exactly this shape.
- Adding a path that works on one artifact's vectors by anything other than R4 or R9.

**Never:**
- Derive the slot range from the live `EMBED_MAX_SECTIONS` — a lowered setting would hide the
  vectors written under a higher one. Revisit: never; it is the defect this rule exists for.
- Fall back to a scan or a filtered query when a by-key read fails or returns nothing — revisit only
  if AWS documents `GetVectors` failing on a missing key.
- Keep the artifact's key list in an annotation or another store — extra state that can drift from
  the index. Revisit if an artifact must hold more than 100 vectors.
- Zero-pad `n` — revisit if a path ever needs an artifact's keys in document order by sorting them as
  strings.
- Key the document vector by the bare `artifact_id` — revisit if a reader outside Arkeology must
  address an artifact's vector without knowing the numbering.
- Migrate existing vectors here: the store migration re-keys them (T90) — revisit if the store
  migration ever ships apart from the numbered keys.
- Retry a failed orphan delete in application code, or put a sleep or jitter in `write.py`
  (`p12-t67-orphan-vector-retry-and-selfheal` R2) — revisit only by a decision that amends that rule.
- Check a group at its bound by a scan or a filtered query (R12): it reads `{artifact_id}#0` by key.

## 7. For the developer agent

### Files to Touch

| File | Action | Notes |
|---|---|---|
| `src/arkeology/constants.py` | Modify | The 100-slot ceiling, imported by `config.py` and the key helper. Widen the module docstring, which describes only string literals, to name the ceiling |
| `src/arkeology/config.py` | Modify | `EMBED_MAX_SECTIONS` gains `le=` the ceiling; its description names it (R2) |
| `src/arkeology/tools/_vector_keys.py` | Create | Builds `{artifact_id}#{n}`; reads one artifact's vectors over `#0..#99` (R4); reads `#k..#99` for the clean-up (R6, R8); reads `{id}#0` for a set of ids, 100 per call (R9), which task 96's check of a group at its bound uses for one id. All through `vectors.get_vectors`, which already chunks at 100, always returns metadata, and asks for data only when told to |
| `src/arkeology/tools/_section_pipeline.py` | Modify | Delete `disambiguate_section_slugs`; `PreparedSection.heading` no longer feeds a key (docstring) |
| `src/arkeology/artifact.py` | Modify | Delete `section_slug` once no caller remains after the line above (R3) |
| `src/arkeology/tools/write.py` | Modify | Step 7 keys `#0..#k-1` and `#0` for the document vector (R1); Step 8's `list_vectors_by_metadata` becomes R6's read of `#k..#99`. Delete `_delete_orphan_vectors_with_retry` and its three constants, `_ORPHAN_DELETE_RETRY_ATTEMPTS`, `_ORPHAN_DELETE_RETRY_SLEEP_SECONDS` and `_ORPHAN_DELETE_TRANSIENT_ERROR_CODES`, with any import that leaves unused (`time`, `random`). Step 8 calls `vectors.delete_vectors` once through `asyncio.to_thread` and, on any exception, writes the failure-log entry at once, with no retry, sleep or jitter (R6; `p12-t67-orphan-vector-retry-and-selfheal` R2 to R4 and its Files row) |
| `src/arkeology/tools/delete.py`, `purge.py` | Modify | The per-artifact `list_vectors_by_metadata` becomes R4's read; delete only what it returned (R5). Purge's two discovery steps unchanged |
| `src/arkeology/tools/freshness.py` | Modify | Source resolution through the R9 helper. Synthesis enumeration unchanged |
| `src/arkeology/tools/_reput.py` (T82), `archive.py`, `lifecycle.py` | Modify | The vector read of the re-PUT cycle and of the already-archived check per R7. The rule holds wherever T82 left each lookup: after this task `list_vectors_by_metadata` with an `artifact_id` filter has no caller in `src/arkeology/tools/`, which one test checks (Testing Approach, step 3) |
| `src/arkeology/tools/link_metadata.py` | Modify | `add_artifact_links`' per-id vector read per R7 |
| `src/arkeology/tools/reconcile.py` | Modify | Re-index keys and prune per R8; the orphan-cleanup replay reads its recorded keys by key; drop `disambiguate_section_slugs`. The sweep is unchanged; its split of a key on `#` becomes a split on the last `#` (R3). The check of a group at `CAS_MAX_ATTEMPTS`, the counting rule and the `error` code on every `failed` and `stuck_failures` entry (R12) are built by task 96 in this same file, after this task and T84; this task does not touch them |
| `src/arkeology/tools/migrate_artifacts.py` | Modify | The per-candidate indexing check reads `{key}#0` (R9) |
| `src/arkeology/tools/_search_helper.py` | Modify | `fetch_vectors_by_artifact_ids` reads `{id}#0` by key (R9) and loses its `$in` chunking. `fetch_vectors_by_metadata` stays for enumerations. Correct the `_NIN_EXCLUSION_BYTE_BUDGET` comment, which cites a filter limit of about 2 KB: AWS's error message states 10,240 bytes, and its counting is consistent with the filter as sent but not confirmed. The budget value is unchanged |
| `src/arkeology/tools/_reference_filter.py` | Modify | Docstring only: one `#0` read per 100 candidates. The candidate loop is unchanged |
| `src/arkeology/clients/vectors.py`, `interfaces.py` | None expected | `get_vectors` already chunks at 100, returns metadata on every call and returns only the keys found; `list_vectors_by_metadata` keeps the scan for enumerations |
| Tests | Create / Modify | See Testing Approach |

### Contracts

These contracts state the by-key behaviour and the key shape, amended with this spec:
`data/s3vectors.artifact.md` (the key shape, `#0` always present, the 100-slot ceiling) and the
module contracts `arkeology.tools.write`, `.archive`, `.delete`, `.purge`, `.link_metadata`,
`.freshness`, `.migrate_artifacts` and `.reconcile` (each one's by-key read). The Phase 15 tool
renames (T78, T82, T84) carry into those contracts. For `.reconcile`, the check of a group at its
bound is already stated there (R12 adds no behaviour to it, and task 96 builds it); the amendment is
that its `#0` read is now one that exists, and that the saved link values it re-applies are
`commit_refs` and `links`, where it says `references`.

Two contracts take the same statement once T82 and T85 have written their parts:

- **`modules/arkeology.tools.lifecycle.md`**, `### set_artifact_status`: archive's by-key invariant —
  one `GetVectors` over `#0..#99` with data and metadata, a re-put of exactly the keys it returned,
  and no scan or filtered query per artifact.
- **`modules/arkeology.tools.read.md`, `.list.md` and `.synthesise.md`**, the link-gate redaction
  lookup T85 states there: each foreign target's `#0` read by key, up to 100 per call, a target with
  no `#0` withheld as one with no vector.

### Testing Approach

TDD: each test file below is written and confirmed failing before the implementation file it gates.
moto 5.2.2 implements `GetVectors` — it returns only the stored keys among those requested and
raises nothing for a missing one — and `DeleteVectors`, which ignores missing keys. It enforces
neither per-call limit, so call sizes are asserted with `mocker.spy` on the vectors client. Every
per-artifact test below also spies that `list_vectors_by_metadata` and `query_vectors` are never
called. NFR-17 and AC-88 (an update completes in under 2 seconds at the target size) are held by
these call-count assertions, not by a timed test: a path that makes one read by key does not grow
with the index, and a timed test at that size would cost more than it proves. Unit fixtures that
seed vectors by hand for a per-artifact path seed numbered keys; fixtures for enumeration paths may
keep any key.

1. Integration (real AWS, run-scoped prefix). The calibration test
   `tests/integration/test_calibration_getvectors_mixed_keys.py` exists, written ahead of the code,
   and was run on 2026-12-15 against an index in `ENHANCED` mode: it passed. It puts five vectors `#0..#4` for
   one artifact, issues one `GetVectors` over `#0..#99` and asserts status 200, exactly those 5 keys,
   each once and with its metadata, and nothing raising (R4); it asserts that the all-absent request
   returns no vector and does not raise, and reports the index's mode. It runs before any Phase 15 task that depends on the key shape is built, and R4's
   sentence on a different outcome applies if the request does not return exactly the stored keys.
   `tests/integration/clients/test_vectors_client.py` → `_vector_keys.py` (R4) then keeps the same
   assertion as a regression guard against a later change in AWS's behaviour, and is written and
   run before the key helper is.
2. `tests/unit/test_config.py` → `constants.py`, `config.py` (R2): 100 accepted, 101 rejected with
   the variable named, default 20.
3. `tests/unit/test_tools__vector_keys.py` → `_vector_keys.py` (R1, R4, R9): key format; one
   `get_vectors` call with exactly `#0..#99`; only stored keys come back, and a set without `#0` is
   returned as it is, so the `#0` lookup finds no indexed vector; 250 ids give calls of 100, 100 and
   50 `#0` keys; an empty set makes no call. One test searches the source of
   `src/arkeology/tools/` and finds no call of `list_vectors_by_metadata` with an `artifact_id`
   filter.
4. `tests/unit/test_tools_section_pipeline.py`, `test_artifact.py` → `_section_pipeline.py`,
   `artifact.py` (R3): delete the disambiguation tests, and the `section_slug` tests if it goes.
5. `tests/unit/test_tools_write.py`, and the integration test in `tests/integration/test_tools_write.py`
   → `write.py` (R1, R6): keys in document order; `#0` for a document vector; duplicate headings get
   distinct keys; 30 sections then 10 leaves exactly `#0..#9`; a create makes no clean-up read, and
   neither does an update that puts exactly 100 vectors. The four tests of the retired retry
   (a transient error then success, an exhausted transient error, a `CredentialError` and a
   non-transient error) become the one test `p12-t67-orphan-vector-retry-and-selfheal` specifies:
   a failed delete, whether a transient `ClientError`, a non-transient one or a `CredentialError`,
   is called exactly once, writes at once a failure-log entry with `failure_step`
   `orphan_vector_cleanup` and the numbered `orphan_keys`, leaves the success response unchanged,
   and no test patches or expects a sleep. The integration test creates an artifact with
   30 sections and updates it to 10 against real AWS, with `EMBED_MAX_SECTIONS` set to 30 in its own
   settings, and asserts that a `GetVectors` over `#0..#99` returns exactly `#0..#9`; it makes 40
   embedding calls.
6. `test_tools_delete.py`, `test_tools_purge.py` → `delete.py`, `purge.py` (R5): one delete call with
   exactly the keys read; none when the read is empty. `test_tools_freshness.py` → `freshness.py` (R9):
   sources resolved by `#0`.
7. `test_tools_archive.py`, the T82 lifecycle tests, `test_tools_link_metadata.py` → `_reput.py`,
   `archive.py`, `lifecycle.py`, `link_metadata.py` (R7): one read with data, one re-put of exactly
   the returned keys, embeddings byte-identical, no embedding call; an id with no `#0` is skipped.
8. `test_tools_reconcile.py` → `reconcile.py` (R3, R8): the re-index prune of `#k..#99` with the
   newer-token exemption; the replay deletes only recorded keys the read returned; one
   `list_vectors_by_metadata` call per run, however many artifacts it repairs; a vector at
   `ns/x.md#draft#2` is attributed to the artifact `ns/x.md#draft`, not to `ns/x.md`.

   The cases for R12 are **built by task 96**, written first as this task's are, in the same file
   (`reconcile.py`) and after this task and T84. For a group at `CAS_MAX_ATTEMPTS`, of each kind,
   they cite the cases of `p12-t62-bounded-reconcile-retry` R2 and R5 and add:
   - Spies show one `head_object` and one `get_vectors` of `{artifact_id}#0`, no embedding call and
     no `put_vectors`.
   - The object gone: pruned, `failure_log_obsolete`.
   - The object's and `#0`'s `last_edited_ulid` equal and later than the newest member's
     `timestamp`: pruned, `failure_log_superseded`, with the group's `commit_refs`, tokenless
     `links`, `revision_history` entries and `verified` entries on the annotations before the prune
     (the last two by ordered union, `revision_history` written last), and a tokened `links` copy not
     applied. With none of them recorded, no annotation put is made.
   - The same with the annotation write failing: not pruned, in `stuck_failures` with
     `error: "annotation_unavailable"` and the counter unchanged.
   - `#0` carrying an older `last_edited_ulid` than the object's, an object with no token, or no
     `#0` at all: in `stuck_failures`, its `reason` ending with `settings.failure_log_path`.
   - A group whose artifact has an unreadable stored `archived`, `generated`, `revised` or `status`,
     or a vector at an earlier release's key, is in `failed` with `error: "corrupt_metadata"`; after
     `CAS_MAX_ATTEMPTS` runs it is still attempted and its counter unchanged, and the run after the
     value is repaired reconciles it.
   - Every `failed` and `stuck_failures` entry carries `error`, asserted on the code and never on
     `reason`: a throttling `ClientError` and an `AnnotationUnavailableError` give `internal_error`
     and `annotation_unavailable`, and a group not attempted this run gives its recorded
     `reconcile_error`, or `internal_error` when it records none.
   - Counting: a throttled replay and an annotation failure leave the group's `reconcile_attempts`
     as it was and record no `reconcile_error`; a replay that fails with `validation_error`
     increments the counter by one and records that code on the group's entries, and a later run
     reports the recorded code for the group once it is at its bound.
9. `test_tools__search_helper.py`, `test_tools__reference_filter.py`, `test_tools_migrate_artifacts.py`
   → `_search_helper.py`, `_reference_filter.py`, `migrate_artifacts.py` (R9, R10): `#0` lookups; a
   foreign artifact seeded only under a heading-slug key is withheld, missing, or unindexed.

**Integration tests broken by this change:** `tests/integration/test_tools_write.py` reads
`artifact_id + "#summary"`; it reads `#0` instead. The run-scoped prefixes are fresh per run, so no
other test meets an earlier key.

**Calibration instruments.** `tests/integration/test_calibration_enhanced_filtered_query.py`
measured the filtered query on 2026-11-12; it needs a `boto3`/`botocore` whose model declares
`QueryVectors.queryMode`, layered over the lock with `uv run --with`, as its module docstring says.
`tests/integration/test_calibration_per_artifact_vector_lookup.py` compared the scan with one query
on a 371-vector index on 2026-09-14. Both seed under an ephemeral `integration-tests/<run-id>`
prefix and tear down what they wrote; neither is part of this spec's gates.
`tests/integration/test_calibration_getvectors_mixed_keys.py` is a third, and it is a gate: it
observes the mixed request every by-key read rests on (step 1), seeds and tears down the same way,
and is run with `-s --log-cli-level=INFO`, as its module docstring says.

**Gates run by hand before a release.** `tests/integration/test_calibration_getvectors_mixed_keys.py`
is one of them. AWS documents the mixed request neither way and the integration suite is in no CI
job (`AGENTS.md` § CI and Quality Gates), so a later change in AWS's behaviour is noticed only if
someone runs it.

**Development stores.** Until T90 lands, a development store written before this spec holds
heading-slug keys that the by-key paths do not see. Run `uv run arkeology` and manual checks against
a fresh write prefix, or migrate the store with T90's command once it exists.

**Mutation.** `_reference_filter.py` is in `only_mutate`; only its docstring changes. After the unit
suite is green, run `uv run mutmut run` alone and triage survivors as AGENTS.md describes.

### Hand-offs

The plan hand-off:

- R12, the `reconcile.py` behaviour it states and the R12 cases of Testing step 8 are built by task
  96, which is blocked by this task and T84. Task 92 is done without them.

The specification hand-off:

- `p12-t62-bounded-reconcile-retry` R2 still says `references`: its table row for a superseded
  group re-applies "its saved `commit_refs` and tokenless `references`". T84 replaces that field
  with `links`, and R12 above says `links`. That spec needs the word changed once T84 lands, and
  the `arkeology.tools.reconcile` text this task amends (Contracts above) carries the same word.
  This task edits neither spec.

The documentation hand-off:

- AGENTS.md § Repository Structure: a `_vector_keys.py` row; the `_search_helper.py` row no longer
  calls `fetch_vectors_by_artifact_ids` an `$in` chunker — it reads each id's `#0` by key; and the
  `constants.py` row, which says "string-literal constants", also names the 100-slot vector
  ceiling.
- AGENTS.md § High-Friction Areas or § Working Conventions: the key shape, and that a per-artifact
  path reads by key, never by scan or filtered query.
- AGENTS.md § CI and Quality Gates, and the release checklist T91 writes: the by-hand gates before
  a release include `tests/integration/test_calibration_getvectors_mixed_keys.py`.
- SERVER-REFERENCE's `EMBED_MAX_SECTIONS` row: the 1–100 range.
- The CHANGELOG **Breaking** entry: a server configured with `EMBED_MAX_SECTIONS` above 100 no longer
  starts, and the store migration re-keys every vector.
