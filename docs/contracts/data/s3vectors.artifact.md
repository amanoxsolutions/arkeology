---
type: Contract
id: s3vectors.artifact
title: s3vectors.artifact
description: The vectors an artifact holds in S3 Vectors — the numbered key {artifact_id}#{n} under a 100-vector ceiling, the embedding, the searchable metadata dict with its filterable and non-filterable keys, the capped commit_refs filter index, the two byte thresholds, what a rebuild derives them from, and how vectors written by an earlier release reach this shape.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p12-t55-metadata-validation.md
    title: T55 — Write-Path Metadata Size + Charset Validation
    last_modified: 2026-11-15T20:35:38Z
  - resource: docs/specs/p12-t58-commit-refs-cap-references-removal.md
    title: T58 — commit_refs Vector-Metadata Cap (20) + references Vector-Metadata Removal + propose_commit_links Multi-Section Fix
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p15-t92-numbered-vector-keys.md
    title: T92 — Numbered Vector Keys and Per-Artifact Vector Access by Key
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/architecture-decisions/adr-2026-05-29-aws-backend-selection.md
    title: AWS S3 + S3 Vectors + Bedrock as the Storage and Embedding Backend
    last_modified: 2026-12-16T09:40:02Z
  - resource: docs/specs/p10-t35-filter-range-operators.md
    title: T35 — Filter Range Operators ($gte / $lte)
  - resource: docs/learnings.md
    title: Learnings
  - resource: tests/integration/clients/test_vectors_filter_semantics.py
  - resource: .docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md
    title: "Architecture review — Arkeology, plan phases 9, 10 and 12"
  - resource: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html
    title: Amazon S3 User Guide — S3 Vectors limitations and restrictions
  - resource: https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-vectors-raises-filterable-metadata-40kb-per-vector/
    title: Amazon S3 Vectors raises the filterable metadata limit to 40 KB per vector (What's New, 20 November 2026)
  - resource: docs/specs/p15-t76-archived-boolean.md
    title: T76 — Archive Marker status → archived (bool)
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t77-open-type-list.md
    title: T77 — Open Type List
    last_modified: 2026-11-15T19:58:25Z
  - resource: docs/specs/p15-t79-provenance.md
    title: "T79 — Provenance: generated / revised; Drop date, author_role, timestamp"
    last_modified: 2026-12-22T14:46:52Z
  - resource: docs/specs/p15-t81-lifecycle-status-in-force.md
    title: T81 — OKF Lifecycle status and the In-Force Default View
    last_modified: 2026-12-22T13:29:49Z
  - resource: docs/specs/p15-t82-lifecycle-change.md
    title: T82 — Change Lifecycle status Without Re-Embedding
    last_modified: 2026-12-22T21:05:46Z
  - resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p15-t88-migration-frontmatter.md
    title: T88 — Migration Skill for OKF v0.2 Frontmatter
    last_modified: 2026-12-22T14:57:13Z
  - resource: docs/specs/p15-t90-store-migration.md
    title: T90 — Store Migration Skill and Command
    last_modified: 2026-12-22T21:27:35Z
  - resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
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

# s3vectors.artifact

## Scope

The vectors an artifact holds in S3 Vectors: their keys, their embeddings and the metadata dict written
beside each embedding, with the size thresholds that dict must meet. This is the artifact's
*searchable* representation. It exists to be found and filtered on, and it is derived: every value in it
can be rebuilt from the artifact's durable stores, and none of it is authoritative. It never holds the
artifact's content or its links, and of what accumulates on an artifact after a write it holds only a
capped index of `commit_refs`.

## Symbols

### cap_commit_refs_for_vectors

```python
def cap_commit_refs_for_vectors(commit_refs: list[str]) -> list[str]: ...
```

**Errors**

None. Total over its input type.

**Invariants**

- Returns the **last** `COMMIT_REFS_VECTOR_METADATA_MAX_ENTRIES` (20) elements — the
  most-recently-appended window, never the first 20, never the full list.
- Never returns fewer than `min(len(commit_refs), 20)` entries.
- The cap applies to the vector-metadata representation only. It is never applied to a value on its way
  to a durable store.
- It is the single shared helper for this cap. Every path that sets `commit_refs` on a vector — a create,
  an update, a link backfill, a reconcile re-index and the store migration — calls it, and none slices
  the list itself.

**Preconditions**

- None beyond the argument type.

**Postconditions**

- The returned list is a suffix of the input, in the input's order.
- The result is **not** a completeness guarantee. A consumer that needs the complete `commit_refs` list
  must read the durable copy.

## Storage Shape

**Key** — `{artifact_id}#{n}`, `n` in decimal with no padding and no sign.

- An artifact holds at most 100 vectors, `#0` to `#99`. The ceiling is both the maximum of
  `EMBED_MAX_SECTIONS` and the number of keys one `GetVectors` call accepts.
- A create, an update and a reconcile re-index number the vectors from 0 in the document order of the
  sections that survive the section pipeline (minimum length, section cap, truncation). An artifact with
  nothing to embed has one document vector, at `#0`. Every indexed artifact therefore holds `#0`.
- The number carries no meaning. Nothing reads a section from a key, so an artifact the store migration
  re-keyed keeps the migration's numbering until its next update or re-index.
- No key is derived from a section heading, and no vector is written at the bare `artifact_id`.
- The artifact id is everything before the **last** `#`. An id may itself contain a `#`, through its file
  extension, so a split on the first one is wrong.

**Embedding** — one per embedded section, or one for the whole document, in the index's fixed dimension.
Only a create, an update and a reconcile re-index compute one. Every other write puts back the stored
embedding unchanged and makes no embedding call.

**Metadata** — one dict, `VectorMetadata = dict[str, str | int | float | bool | list[str]]`. A write puts
the same dict on every vector it writes for an artifact, in one `PutVectors` call.

Always present:

| Key | Type | Filterable | Notes |
|---|---|---|---|
| `artifact_id` | `str` | Yes | The full S3 key. Identifies the artifact across every store |
| `scope` | `str` | Yes | The writing server's `write_prefix` |
| `type` | `str` | Yes | Free-form, exactly as supplied. `$eq` matches it exactly, case included |
| `team` | `str` | Yes | |
| `project` | `str` | Yes | |
| `tier` | `int` | Yes | An integer, not a string |
| `archived` | `bool` | Yes | A native boolean. A string, a number (`0` and `1` included) or no value at all is malformed |
| `title` | `str` | No | Raw UTF-8 |
| `visibility` | `str` | Yes | |
| `description` | `str` | No | |
| `generated_by` | `str` | Yes | First authorship: the stored actor string, verbatim |
| `generated_at` | `str` | Yes | First authorship: the stored timestamp string, verbatim |
| `last_edited_ulid` | `str` | Yes | The token of the last content write. Empty string when the artifact's object carries none |

Present only when there is a value. The key is otherwise omitted, never written as an empty string, a
default or `[]` (S3 Vectors rejects an empty array):

| Key | Type | Filterable | Notes |
|---|---|---|---|
| `status` | `str` | Yes | The document's lifecycle status, and nothing else: exactly `draft`, `stable` or `deprecated`. No key means no lifecycle status, which is a real state and never hides the artifact. Any other value is malformed |
| `revised_by` | `str` | Yes | Latest revision: the stored actor string, verbatim. Present exactly when `revised_at` is |
| `revised_at` | `str` | Yes | Latest revision: the stored timestamp string, verbatim. Both keys are absent until the first update, unless the create carried the document's own `revised` |
| `tags` | `list[str]` | Yes | A list, so `$eq` matches an individual element |
| `commit_refs` | `list[str]` | Yes | The most recent 20 entries. A **derived filter index**: it lets a filter answer "which artifacts carry commit ref X", and is never read back as a source of truth |

Never written: `date`, `author_role`, `timestamp`, `source_artifacts`, `references`, `sources`,
`relationships`, a revision history, a verification event, a section heading, or artifact content.

**Non-filterable keys** — exactly `NON_FILTERABLE_METADATA_KEYS`: `description`, `source_artifacts`,
`title`, `author_role`. The tuple must equal the non-filterable slots the externally created index
declares. `source_artifacts` and `author_role` are declared and never written: they stay in the tuple
because a declared slot cannot be withdrawn without re-creating the index. Every other key is filterable
and counts against the filterable budget.

**Budgets** — two thresholds, measured on the dict about to be written:

| Budget | Limit | Measured over |
|---|---|---|
| `VECTOR_FILTERABLE_METADATA_MAX_BYTES` | 2048 | UTF-8 JSON serialization of the keys *not* in `NON_FILTERABLE_METADATA_KEYS` |
| `VECTOR_TOTAL_METADATA_MAX_BYTES` | 40960 | UTF-8 JSON serialization of the full dict |

A create, an update, a lifecycle change, a link backfill, a reconcile re-index and the store migration write no
dict that is over either one.

The two are the guard's own thresholds, not the index's limits. The index the server requires runs in
`ENHANCED` mode, where AWS documents up to 40 KB of filterable and 100 KB of total metadata per vector,
at most 50 keys, and at most 2 KB for any one filterable string value, a list element included; a
`CLASSIC` index allows 2 KB and 40 KB. The local JSON byte count under-measures what the index counts, so
a threshold sits below the limit it protects. It changes only by an operator decision that rests on a
calibration against the real index, for the filterable key set above, measuring in local bytes where AWS
starts rejecting. The total threshold stays at or above the filterable one plus the largest
non-filterable content a write can carry; below that it would refuse writes the filterable threshold
admits.

## Compatibility Guarantees

### Keys and access

- The key shape, its separator and the 100-vector ceiling may not change without a store migration.
- One `GetVectors` over `#0` to `#99` returns exactly the vectors an artifact holds: a stored key comes
  back, and a missing one is omitted without an error. The keys returned are the complete set, even
  without `#0` among them. The range is always the full 100 and never derived from the live
  `EMBED_MAX_SECTIONS`, because an artifact written under a higher setting keeps vectors above a lowered
  one.
- An artifact's metadata is read from its `#0`. An artifact whose `#0` is not returned has no indexed
  vector.
- One artifact's vectors, or its metadata, are never looked for by a `ListVectors` scan or a filtered
  `QueryVectors`, not even when a read by key fails or returns nothing. A filtered query omits vectors of
  an artifact that holds more than 10, with no error and nothing to show it.
- Only keys a read returned are deleted. How the index treats the deletion of a missing key is not relied
  on.
- An update and a re-index put the new vectors at `#0` to `#{k-1}` first, then read `#k` to `#99` and
  delete what is left over, so the artifact is never without vectors in between. When that deletion
  fails, vectors of an earlier version stay above `#{k-1}`, searchable and carrying that version's
  metadata. A reader that meets several vectors of one artifact must tolerate their disagreeing.

### Fields

- `artifact_id` may never be removed, renamed or retyped. It is the join key across the stores.
- `scope` is a label any writer with access to the shared index can set, so it is not proof of ownership.
  The store migration treats a vector as its own only when `scope` equals the write prefix **and** the
  key starts with the write prefix and `/`.
- `tier` stays an `int` and `tags` a `list[str]`. A consumer may rely on numeric comparison and on `$eq`
  element-in-list filtering.
- `archived` is on every vector this shape allows, `false` from creation, and `true` only after an
  archive. No path may create a vector without it: the startup store-shape check refuses to start the
  server when a vector whose `scope` is the write prefix has no `archived` key. `archived $eq false` and
  `$eq true` match native booleans only, so a filter on either value leaves a malformed vector out.
- `type` is never folded, trimmed, normalised or checked against a list, on write or in a filter. A
  synthesis is a vector whose `type` is exactly `Synthesis`.
- The provenance strings are the ones the object holds, byte for byte. No path stamps, reformats or
  derives one while writing a vector. They are compared as parsed times, never as text.
- Only an update moves `revised_by`, `revised_at` and `last_edited_ulid`. An archive, a lifecycle change,
  a link backfill and a reconcile leave them, and `generated_by` and `generated_at`, as they are.
- **Three operations rewrite metadata in place**: an archive sets `archived`, a lifecycle change sets or
  removes `status`, and a link backfill that adds commit references sets `commit_refs`. Each puts back
  every vector it read under the same key, with the same embedding and every other metadata key
  unchanged. A backfill of sources or relationships alone writes no vector.
- An update sets `status` in every vector to the value the call supplies, removes the key from every
  vector when the call supplies `null`, and carries the stored value, or its absence, forward when the
  call omits it.
- **A malformed value is never defaulted.** A vector whose `archived` is not a boolean, whose `status` is
  present and not one of the three values, or whose provenance is missing, half present or unreadable is
  left out of a listing or search result and counted as malformed. No reader derives `archived` from
  `status`.
- `commit_refs` is a bounded, most-recent-N view. A consumer may never treat it as the complete set,
  derive a count of an artifact's commit references from it, or read it back as the link's state. A filter
  on it therefore misses an artifact's older references. The cap is a property of the index, not a limit
  on stored data.
- The 20-entry cap rests on a measurement, not on the byte thresholds: an `ENHANCED` index must accept at
  least 20 entries beside a worst-plausible payload of the filterable keys above. Changing the set of
  filterable keys, or the per-vector filterable limit the index applies, voids that measurement and
  requires a new one before the cap is trusted.
- Artifact content may never be stored here.

### Filters

- **A range on a string value is evaluated in process, never by the index.** The index accepts the range
  operators on numeric values only and rejects a range on a string — `last_edited_ulid`, `generated_at`,
  `revised_at` or any other `str` key — with a `ValidationException`. A string range is therefore applied
  by the server after the vectors are fetched and never placed in a filter expression sent to the index;
  a time bound the index itself must apply needs a numeric field. That the in-process filter evaluator
  accepts a string range proves nothing about the index: the unit suite's query double uses that same
  evaluator, so a string range sent to the index passes every unit test and fails only against the real
  service.
- **A filter on a key that may be absent states the missing case with `$exists`.** AWS does not document
  whether `$ne` or `$nin` matches a vector without the key, so no filter may depend on it. "Not
  deprecated" is `status` absent, or `status $nin ["deprecated"]`.

### Rebuild

- `reconcile_index` can rebuild every vector of an artifact from its S3 object and the `commit_refs`
  annotation. It never carries a value over from the vector it replaces, never invents one, and reads no
  clock.
- A rebuild writes no vector for an artifact whose stored `archived`, `generated`, `revised` or `status`
  is present but unreadable, or whose `archived` or `generated` is missing. An absent `status` or
  `revised` is legitimate and gives no key.
- `reconcile_index` also repairs in place a vector whose `archived` is missing or not a boolean, from the
  object's value when that is readable, keeping its embedding and every other key. It does so only when
  all such vectors of the artifact are at numbered keys. There is no such repair for `status`, whose
  absence is legitimate.
- The index dimension is immutable once created. A change to the configured embedding dimensions requires
  deleting and re-creating the index, losing every vector; `reconcile_index` rebuilds them from S3.

### Vectors written by an earlier release

- An earlier release keyed vectors `{artifact_id}#{heading slug}` or by the bare `{artifact_id}`, and
  wrote `date`, `author_role`, `source_artifacts`, `references`, an archive marker `active` / `inactive`
  in `status`, and legacy `type` values. **Such a vector reaches this shape only through the store
  migration**, `arkeology-migrate-store`. The server never writes at an earlier key or translates a legacy
  value.
- The migration moves every own-namespace vector whose artifact it can migrate to a numbered key by copy:
  it puts the copy, with the stored embedding and the migrated metadata, before it deletes the earlier
  key. It makes no embedding call. The migrated metadata is written at numbered keys only, so a vector
  still at an earlier key keeps its legacy metadata, and an interrupted migration stays visible to the
  store-shape check.
- On a migrated vector, `archived`, `type`, the provenance keys and `status` come from the migrated object,
  `commit_refs` is the merged list, capped, the legacy keys are gone, and every other key is as it was.
  The migration adds no `last_edited_ulid`, so a reader treats an absent one as the empty string.
- A vector left over from an earlier version of the artifact is re-keyed like the others and stays
  searchable until the artifact's next update or re-index removes it.
- An artifact with more vectors to re-key than the free numbers from 0 to 99 is not migrated, and nothing
  is written for it. A legacy vector whose S3 object is confirmed gone is deleted.
- No per-artifact path reads a vector by an earlier key, except the store migration, to re-key it, and
  reconcile's orphan-cleanup replay, which reads the keys a failure-log entry recorded and treats a
  missing one as already gone.
- An enumeration may still meet such vectors, in another team's prefix that has not been migrated or
  wherever a server of the earlier release wrote after the migration. They are malformed: a filter on
  `archived` leaves them out, and a read by key finds no `#0`, so their artifact counts as having no
  indexed vector. Reconcile leaves a vector it meets at an earlier key as it is and reports the artifact
  for the store migration.
