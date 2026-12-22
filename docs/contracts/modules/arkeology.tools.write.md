---
type: Contract
id: arkeology.tools.write
title: arkeology.tools.write
description: The create_artifact and update_artifact MCP tools — create stores an artifact only when its key is new, update replaces one that exists by its id without ever moving the key; both validate before writing, order the stores durable-first, and update carries forward what a content write must not lose under a bounded compare-and-swap.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p2-t7-write-artifact.md
    title: T7 — Write Artifact Tool
    last_modified: 2026-11-09T11:30:23Z
  - resource: docs/specs/p8-t26-concurrent-embedding.md
    title: Write Performance P1 — Concurrent Embedding + Batched put_vectors
    last_modified: 2026-11-09T15:56:54Z
  - resource: docs/specs/p8-t28-section-caps.md
    title: Write Performance P3 — Configurable Section Caps
    last_modified: 2026-11-09T13:29:44Z
  - resource: docs/specs/p12-t46-references-field.md
    title: T46 — references First-Class Field on Artifact + write/read/list Surfacing + Filter
    last_modified: 2026-11-15T20:28:28Z
  - resource: docs/specs/p12-t47-annotation-dual-write.md
    title: T47 — Annotation Dual-Write in the Write Path + Tier-3 Overwrite Preservation
    last_modified: 2026-11-15T20:35:38Z
  - resource: docs/specs/p12-t55-metadata-validation.md
    title: T55 — Write-Path Metadata Size + Charset Validation
    last_modified: 2026-11-15T20:35:38Z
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
  - resource: .docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md
    title: "Architecture review — Arkeology, plan phases 9, 10 and 12"
  - resource: docs/specs/p15-t76-archived-boolean.md
    title: T76 — Archive Marker status → archived (bool)
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/specs/p15-t77-open-type-list.md
    title: T77 — Open Type List
    last_modified: 2026-11-15T19:58:25Z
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
  - resource: docs/specs/p15-t87-supplied-ids.md
    title: T87 — Producer-Supplied id Becomes the Artifact Id
    last_modified: 2026-12-15T10:01:45Z
  - resource: docs/specs/p15-t88-migration-frontmatter.md
    title: T88 — Migration Skill for OKF v0.2 Frontmatter
    last_modified: 2026-12-22T14:57:13Z
  - resource: docs/specs/p12-t67-orphan-vector-retry-and-selfheal.md
    title: T67 — Orphan-Vector Failure Logging + reconcile_index Self-Heal Repair
    last_modified: 2026-11-15T20:28:28Z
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

# arkeology.tools.write

## Scope

The single-artifact write boundary: `create_artifact` stores an artifact whose key is new, and
`update_artifact` replaces one that exists. Each writes three stores in one call (the S3 object, the
object's annotations and the vector index), and the ordering and failure semantics between them are the
contract. What each store holds is the data contracts' matter and is not repeated here.

## Symbols

### create_artifact

```python
async def create_artifact(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface,
    type: str,
    team: str,
    project: str,
    tier: int,
    title: str,
    description: str,
    content: str,
    visibility: str,
    generated: dict[str, str],
    revised: dict[str, str] | None = None,
    id: str | None = None,
    status: str | None = None,
    tags: list[str] | None = None,
    commit_refs: list[str] | None = None,
    sources: list[dict[str, Any]] | None = None,
    relationships: list[dict[str, Any]] | None = None,
    file_extension: str = ".md",
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`.

- `validation_error` — nothing was written to any store and no failure-log entry was created. Returned
  when:
  - the key already exists, whether it was found so or a concurrent create landed first. The response
    carries `artifact_id`, and the message names `update_artifact`;
  - `type` is empty, whitespace-only or contains a control character. No other `type` is refused;
  - `tier` is neither 2 nor 3, `title` is over length or contains a control character, `description` is
    over length, `file_extension` does not start with `.`, or another field value is invalid;
  - `id` is supplied and not acceptable. The message is exactly
    `id must be 1-128 characters from A-Z, a-z, 0-9, '.', '_' and '-', must start and end with a letter or digit, and must not contain '..'`
    and never echoes the value. An empty string is a supplied id that fails;
  - `generated` or `revised` is not a valid block, naming the field: a missing `by`, a key other than
    `by` and `at`, a `by` that is not an actor (`human:<id>`, `process:<id>` or `<producer>/<version>`),
    or an `at` that does not parse as ISO 8601 with a UTC offset, a bare date included. In `revised` a
    missing `at` is refused too;
  - `status` is a value other than `draft`, `stable` or `deprecated`, letter case included. The message
    names the three values and `archive_artifact`;
  - an entry of `sources` or `relationships` is invalid, naming the entry, for example
    `sources[2].resource`: it is not an object; it lacks a non-empty string `resource`, or `to` or
    `type`; a source's `id` or `title` is not a non-empty string free of control characters; an
    `arkeology://artifact/` target is neither a clean full key nor an acceptable bare id;
    `last_modified` is not an offset-aware ISO 8601 timestamp; `to` is not an acceptable id; `namespace`
    is empty, holds whitespace or a control character, or starts or ends with `/`; or it carries the
    reserved key `withheld`;
  - the frontmatter `sources:` list in `content` has a shape the link rewrite cannot edit: a flow-style
    list over more than one line, a list holding an anchor or an alias, or a block scalar. The message
    names `sources` and says the list must be written in block style or on one line. The shape alone
    decides, whether or not the list holds a link to rewrite;
  - `type` is exactly `Synthesis` and `sources` is omitted or empty. The message names `sources` and says
    that a synthesis needs at least one;
  - the encoded links exceed the annotation payload limit, or the assembled metadata breaches a budget;
  - the tool call passes a name it does not take but once did, or that belongs to another tool. The
    message names the replacement: `overwrite` → `update_artifact`; `date` and `timestamp` →
    `generated.at`; `author_role` → `generated.by`; `source_artifacts` → `sources`; `references` →
    `relationships`; `verified` → `add_artifact_verification`. The server refuses these before
    dispatch, as it refuses a call to the tool name `write_artifact`, naming `create_artifact` and
    `update_artifact`.
- `partial_write` — the S3 object was written, and a later step failed for a cause that is not
  separately diagnosable: the annotation write, the embedding or the vector write. Carries
  `artifact_id` and `failure_logged`.
- `annotation_unavailable` — the annotation write that follows the object write found the annotation
  store unavailable or access to it denied. The object is durable, and the response carries
  `failure_logged`. Every create writes an annotation, so a drifted annotation permission fails every
  create this way, including one that supplies no link.
- `credential_error` — an AWS call raised `CredentialError`, the lookup that completes a source's
  `last_modified` included. The response carries `failure_logged` when, and only when, the object write
  had landed.
- `internal_error` — that lookup failed for any cause other than credentials, throttling included, and
  nothing was written; or any otherwise unhandled exception.

**Invariants**

- **A create never replaces anything.** The object write is conditional on the key being new, and that
  condition is the only uniqueness check. No existence read precedes it, so there is no check-then-act
  window, and of two concurrent creates of one key exactly one succeeds.
- **A synthesis is never written without a source.** An artifact whose `type` is exactly `Synthesis` is
  created or updated only with at least one `sources` entry, of any kind: an Arkeology artifact or an
  external resource. The rule is on what a call writes; it does not look up whether a named artifact exists.
- **The key is never random.** A supplied `id` is the bare id, verbatim: never slugified, lowercased,
  trimmed, suffixed or stripped of an extension, and `type`, `tier`, `title` and `generated` then play no
  part in the key. With no `id`, the id is generated deterministically from the artifact's attributes, a
  tier-2 one on the UTC calendar day of the resolved `generated.at`.
- Supplied and generated ids share one id space per write prefix, and whichever lands first holds the
  key. Nothing compares supplied with generated ids, and ids that differ only in letter case are two
  artifacts.
- Every validation runs before the object write, any failure-log append and any embedding. Every check
  that needs no stored state also runs before any storage call.
- Metadata budgets are measured on the actual serialized representations about to be written.
- **Provenance is resolved once per call.** An `at` is converted to UTC and truncated to whole seconds.
  An omitted `generated.at` takes the server's clock; `revised.at` has no clock fallback. `by` is kept
  verbatim. No order is enforced between the two times, and a future time is accepted. The same resolved
  value serves the key and every store.
- `type` is stored exactly as supplied and never checked against the recommended types.
- The artifact is created not archived. No parameter sets the archive marker: `archive_artifact` owns it.
- With no `status` the artifact has no lifecycle status; no default is written. `status` is never derived
  from the content's frontmatter, and neither is a verification.
- **Links are stored as supplied, except for two completions.** A source that names a bare id,
  `arkeology://artifact/{id}`, is expanded to the full key in the server's own write prefix, extension
  `.md`. Then a source that names an Arkeology artifact and has no `last_modified` gets the target's
  latest revision time, or its first-authorship time when it was never revised, if the writer may read
  the target. A target that has no indexed vector, is not readable by the writer or has unreadable
  provenance leaves `last_modified` absent and **the response does not say so**, because distinguishing
  the cases would reveal whether a foreign artifact exists. The lookup reads by key and passes the
  cross-namespace gate, and none is made when no entry needs it. **A lookup that itself fails is not one
  of those cases**: the call fails before any write, because a baseline left out could never be filled
  later and nothing would say so. Nothing is deduplicated, no `namespace`
  is added to a relationship, and unknown keys are kept unvalidated.
- **Every `arkeology://artifact/` link the content holds is stored as a full key with no fragment and no
  query.** The rewrite covers markdown body links and the `resource:` values of the frontmatter
  `sources:` list, and runs once, before the content is sectioned, embedded and stored, so the three
  agree.
  - A bare id is expanded as in the `sources` field.
  - A body link's `#fragment` becomes a note right after the link, ` ("<fragment>" section)`; an empty one
    gives none. A frontmatter value's fragment, and any `?query`, are dropped without a note.
  - Fenced code, inline code spans, bare prose mentions, the frontmatter `relationships:` block, every
    other key of a source, and a link whose target is not valid are left as written.
  - Every other byte of the content is stored as supplied, and rewriting stored content again changes
    nothing. The completion of `last_modified` never touches the content.
- Store ordering is S3 object, then annotations, then vectors: durable before searchable, so a failed
  vector write leaves an orphan that `reconcile_index` repairs, never lost content.
- **The revision history starts with the create.** It is written in the annotation step as the resolved
  `generated`, followed by the resolved `revised` when the create carries one.
- **The annotation step after the object write runs in the carried set's order, `revision_history` last**,
  so a crash between two of its writes never leaves a history without its links.
- `create_artifact` records no verification.
- A failed annotation write is **never reported as a success**. The object is durable at that point, so
  it returns `partial_write`, or `credential_error` / `annotation_unavailable` where the cause is
  diagnosable. The code names the cause and never changes the durability facts.
- Section embedding goes through the shared `_section_pipeline`, which applies the minimum-length
  filter, the maximum-sections cap and per-section truncation. `reconcile_index` uses the same pipeline,
  so a section truncated at write time is not re-submitted full-length on replay. Truncation shortens
  the embedding input only, never what is stored.
- Concurrent embed calls per artifact are bounded by the configured section concurrency.
- A create makes no clean-up read of the vector index.

**Preconditions**

- `generated.by` and `revised.by` name the writer truthfully. The server checks their form only.
- `revised` is the document's own latest revision, supplied when the document was already revised before
  it reached the store.
- A caller recording a verification calls `add_artifact_verification` after the create.

**Postconditions**

- On success, returns `{"artifact_id": str, "sections_indexed": int, "last_edited_ulid": str,
  "sources": list, "relationships": list}` and nothing else. `artifact_id` is the full key. `sources`
  and `relationships` are the entries as stored, completions included, and `[]` when none was supplied.
  There is no success-with-a-warning shape.
- On success all three stores agree: the object is present, its annotations hold the links and the
  history, and the artifact has one vector per indexed section, or one for the whole document when no
  section qualified.
- `last_edited_ulid` is new on every create, and is the value an update's `if_match` takes.
- Every response returned as an error after the object write landed carries `failure_logged: bool`:
  `true` when the failure-log entry was appended, `false` when the append itself failed. No other
  response carries it. On `true`, the artifact is content-complete and `reconcile_index` can complete
  it. On `false` no entry exists, `message` does not claim one was recorded, and `reconcile_index` cannot
  complete the write from the log; the server's stderr ERROR record names the artifact and the failed
  step but holds none of the entry.
- A failure-log entry written after the object write names the step that failed and carries every
  non-empty annotation value the write was applying (commit references, links, revision history), in full
  and uncapped, with the `last_edited_ulid` the write generated. An absent value means there is nothing to
  restore, never "clear the field".

### update_artifact

```python
async def update_artifact(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface,
    artifact_id: str,
    title: str,
    description: str,
    content: str,
    visibility: str,
    revised: dict[str, str],
    type: str | None = None,
    team: str | None = None,
    project: str | None = None,
    tier: int | None = None,
    status: str | None | EllipsisType = ...,
    tags: list[str] | None = None,
    commit_refs: list[str] | None = None,
    sources: list[dict[str, Any]] | None = None,
    relationships: list[dict[str, Any]] | None = None,
    if_match: str | None = None,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. Every failure is a returned dict carrying `"error"` and `"message"`.

- `access_denied` — `artifact_id` is not in the server's own write prefix. Returned before any read.
- `not_found` — no object exists at `artifact_id`, compared exactly, letter case included; or the object
  was deleted while the update ran, seen on a re-read or by the conditional object write itself, before
  any object write of this call had landed. Nothing was written and no failure-log entry is appended.
- `validation_error` — nothing was written to any store and no failure-log entry was created. Returned
  when:
  - `type`, `team`, `project` or `tier` is supplied and differs from the stored value, naming the field;
  - the stored `type` is exactly `Synthesis` and `sources` is omitted or empty, on `create_artifact`'s terms;
  - `revised` is missing or not a valid block, on the terms `create_artifact` states for `generated`;
  - `title`, `description`, `type`, `status`, a `sources` or `relationships` entry, or the shape of the
    content's frontmatter `sources:` list is invalid, on `create_artifact`'s terms;
  - the encoded links, or the revision history with this update's entry added, exceed the annotation
    payload limit;
  - the metadata breaches a budget, measured with what the update carries forward;
  - the tool call passes a removed name or one that belongs to another tool. The message names the
    replacement: `overwrite` → `update_artifact`; `date` and `timestamp` → `revised.at`; `author_role` →
    `revised.by`; `generated` → `revised`; `source_artifacts` → `sources`; `references` →
    `relationships`; `verified` → `add_artifact_verification`. The server refuses these before dispatch.
- `conflict` — nothing this call wrote is durable and no failure-log entry is appended. Returned when
  `if_match` is supplied and the stored `last_edited_ulid` differs from it or is absent, or when the
  bounded retry cycle ended with every attempt's object write refused.
- `corrupt_metadata` — a stored value the update must read and carry cannot be read, and nothing was
  written: `tier`, `generated` (missing included), the commit references, the revision history or the
  verifications. The message names the value, and never carries an annotation's payload. Once this call's
  own object write has landed, an unreadable value is reported as `partial_write` instead.
- `partial_write` — an object write of this call landed, and a later step failed for any cause but the
  two below: the annotation write, the embedding, the vector write, or the retry cycle running out; or a
  later attempt that failed to read, that found the object gone, a supplied `type`, `team`, `project` or
  `tier` no longer matching, or a stored value it must carry unreadable, or that breached a size or
  budget limit. Carries `artifact_id` and `failure_logged`.
- `annotation_unavailable` — the annotation store is unavailable or access to it is denied, on the
  read-forward or on the annotation write. The response carries `failure_logged` when, and only when,
  this call's object write had landed.
- `credential_error` — an AWS call raised `CredentialError`, on any attempt or in the lookup that
  completes a source's `last_modified`. It carries `failure_logged` on the same terms.
- `internal_error` — that lookup failed for any cause other than credentials, throttling included, and
  nothing was written; or any otherwise unhandled exception raised while nothing this call wrote is
  durable.

**Invariants**

- **An update never creates and never moves the key.** It writes to `artifact_id` and derives no key, so
  the id stays the same whatever `title` or `revised` says, for supplied and generated ids alike.
  Existence is a condition on the write, never a separate check.
- **There is no partial patch.** Title, description, content, visibility, tags, sources and relationships
  become exactly what the call supplies, and an omitted optional one takes its create default. `status`
  and `commit_refs` are the exceptions, as stated below.
- `type`, `team`, `project` and `tier` cannot change. They are accepted so that a caller may send back
  what it created with, and the stored value is the one written. The comparison runs on every attempt's
  read.
- **Three things are carried forward from the state read in the same attempt**: the archive marker, which
  an update never sets or clears; `generated`, byte for byte; and the recorded verifications, unchanged.
- **`status` is kept unless the call decides it.** A supplied value replaces the stored one, `None`
  removes it, and an omitted `status` (the `...` default, or no key in a bulk descriptor) leaves the
  stored value, or its absence, as it was. So an update never returns a deprecated artifact to the
  in-force view by omission.
- **`commit_refs` accretes; `sources` and `relationships` are replaced.** Commit references are an audit
  trail: the stored ones are read from the annotation store, their only authority, and the supplied ones
  are merged in. The two link lists are claims about the artifact's present links: each is set to exactly
  the supplied list, and omitting one clears it. The stored links are never read, so an unreadable one
  does not block the update that replaces it. The two behaviours must not be unified.
- An unreadable stored `revised` does not block an update either, because the update replaces it.
- `sources`, `relationships` and `content` get the completions and the link rewrite `create_artifact`
  states, once per call and before any write, and a failed lookup fails the update as it fails a create.
- **`revised` is resolved once per call**, on the terms `create_artifact` states for `generated`: an
  omitted `at` takes the server's clock, and no order is checked against the stored times. Every attempt
  writes the same block.
- **An update adds exactly one entry to the revision history**, equal to its resolved `revised` and last
  in the list, whichever attempt lands. An entry equal to it, with the same `by` and the same `at`, that a
  later attempt reads is the one an earlier attempt of this call restored, and is not added again. What
  the first attempt read is kept whole and in order: an update never removes or merges an entry an earlier
  write left, so a create and an update by one actor in the same second leave two equal entries.
- **The object write and the annotation write share one bounded compare-and-swap cycle**, of
  `CAS_MAX_ATTEMPTS` attempts. The object write is conditional on the ETag read in the same attempt, and
  the annotation write on the ETag that object write returned. A conflict from either retries the whole
  cycle, never the failed half alone, because re-applying annotations alone would attach them to an
  object another writer has since replaced.
- **The restore after the object write runs in the carried set's order, `revision_history` last**, so a
  crash between two of its writes never leaves a history without its links.
- **A retry merges into what earlier attempts read, starting from the caller's original values.** This
  call's own object write clears the annotations, so what an earlier attempt read forward is kept when a
  later read finds it absent. Nothing already merged with the caller's values is merged again as though
  it had been stored.
- **`if_match` is checked on every attempt until this call's own object write lands, and never after.**
  That write is conditional on the ETag read together with the matching token, so the condition is then
  proven, and a later attempt would read this call's own new token.
- `if_match` detects a create or an update by someone else and nothing more. An archive, a lifecycle
  change, a link backfill, a verification and a reconciliation do not move the token. Without `if_match`,
  racing updates are last-writer-wins.
- **The code follows durability.** While nothing this call wrote is durable, each failure takes its own
  code and appends no failure-log entry. Once any attempt's object write has landed, the content is
  replaced and the annotations are cleared, so **every** later failure appends an entry and returns
  `partial_write`, or `credential_error` / `annotation_unavailable` when that is the cause. No
  `validation_error`, `corrupt_metadata`, `not_found`, `conflict` or `internal_error` follows an object
  write that landed. The update never recreates an object it finds gone, on either side of that line. The entry's
  `failure_step` is one of `write_cas_reread`, `annotation_read`, `write_budget_recheck`,
  `write_content_put`, `annotation_write`, `bedrock_embed` and `put_vector` (a create uses the last three
  only), and `orphan_vector_cleanup` for a failed clean-up delete. It names the step that failed, a budget
  re-check included, so that whoever reads the log is not pointed at the annotation store for an oversize
  value. Nothing branches on the value.
- **A recorded budget breach replays deterministically**: `reconcile_index` restores the same oversize
  value and breaches again, until the artifact is reported as stuck. Recording nothing would be worse,
  because the artifact still has vectors and no reconciliation would ever visit it.
- A failed annotation write is **never reported as a success**, on the terms `create_artifact` states.
- Store ordering, the section pipeline and the embedding bound are `create_artifact`'s.
- **Leftover vectors of the previous version are found by key.** The update first puts its new vectors,
  which replace the previous version's in the same numbered places, so the artifact is never without
  vectors. It then reads the remaining places with one `GetVectors` and deletes exactly the keys that
  read returned; an update that fills every place makes no such read. No `ListVectors` scan and no
  filtered query looks for them: a scan pages every team's area on every update, and a filtered query
  silently returns only part of an artifact's vectors above 10.
- **A failed clean-up does not fail the update.** The delete is not retried beyond the SDK client's own
  retries. A failed delete appends a failure-log entry that lists the leftover keys, and a failed
  clean-up read is logged only. The response is the ordinary success either way.

**Preconditions**

- `artifact_id` is a full own-namespace key, as the write and read tools return it.
- A caller that omits `sources`, `relationships` or `tags` intends to clear it.
- A caller that must not replace another writer's content passes, as `if_match`, the `last_edited_ulid`
  it last read.

**Postconditions**

- On success, returns the same five fields as `create_artifact`, with the same meaning.
- On success `revised` is this call's block, the last entry of the revision history equals it, and
  `generated` is unchanged.
- `last_edited_ulid` is new on every update.
- On success all three stores agree on the new version, except that vectors of the previous version may
  remain when the clean-up failed.
- Every response returned as an error after an object write of this call landed carries
  `failure_logged`, with the meaning `create_artifact` gives it, and no other response does.
- A failure-log entry written after the object write carries what `create_artifact`'s does, the revision
  history with this update's entry included, and the verifications carried forward. The object write has
  cleared the annotations, so the entry is the only copy they can be restored from.
