---
type: Contract
id: arkeology.tools.migrate_artifacts
title: arkeology.tools.migrate_artifacts
description: The migrate_artifacts MCP tool — bulk one-time import from inline text or from files inside one operator-set directory, with generated descriptions, dry-run by default, and a skip-never-overwrite guarantee that makes re-running a migration idempotent and non-destructive.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p9-t30-write-artifacts.md
    title: Write Performance Z1 — write_artifacts + migrate_artifacts + P4 Section Truncation
    last_modified: 2026-11-15T20:19:59Z
  - resource: docs/specs/p12-t56-deterministic-content-reference-rewrite.md
    title: T56 — Deterministic Server-Side Content Reference Rewrite (Frontmatter + Body)
  - resource: .docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md
    title: "Architecture review — Arkeology, plan phases 9, 10 and 12"
  - resource: docs/specs/p8-t29-migrate-skill.md
    title: Write Performance L1+L2 — Migration Skill Parallel Writes
    last_modified: 2026-06-02T00:00:00Z
  - resource: docs/specs/p7-t25c-migration-skill-two-pass-classification.md
    title: Migration Skill — Two-Pass File Classification
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p9-t31b-migration-skill-exclusion-gate.md
    title: T31b — Migration Skill Exclusion Gate and ADR Gate Removal
    last_modified: 2026-11-15T20:19:59Z
  - resource: docs/specs/p12-t61-migration-self-heal.md
    title: T61 — Migration Self-Heal — skipped_unindexed Classification
    last_modified: 2026-11-15T20:28:28Z
  - resource: docs/specs/p10-t39-caller-controlled-artifact-concurrency.md
    title: T39 — Caller-Controlled artifact_concurrency on write_artifacts and migrate_artifacts
    last_modified: 2026-11-15T20:19:59Z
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
  - resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
generated:
  by: "axians-tech-writer/claude-opus-5"
  at: 2026-09-04T00:00:00Z
revised:
  by: "axians-architect/claude-opus-5-6"
  at: 2026-12-22T14:58:53Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-fable-5-2"
    at: 2026-11-15T21:22:34Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.tools.migrate_artifacts

## Scope

The bulk-import boundary, used once per project when adopting Arkeology on an existing codebase.
It runs against a corpus the caller does not fully control, so its non-destructive and
re-runnability guarantees carry more weight than its throughput. It is also the only tool that reads
files from the server's own machine, so it bounds what a caller can make the server read.

## Symbols

### migrate_artifacts

```python
async def migrate_artifacts(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface,
    descriptors: list[dict[str, Any]],
    dry_run: bool = True,
    artifact_concurrency: int = 3,
) -> dict[str, Any]: ...
```

**Errors**

Never raises. A whole-call failure is a returned dict carrying an `"error"` key; per-descriptor
failures are reported inside their own entries.

- `validation_error`, for one entry, **in both `dry_run` modes**. Where the failure is placed is stated
  under Postconditions. Returned when:
  - the descriptor carries both `path` and `content`, or neither. The message names both keys. A key
    counts as carried whatever its value, so `content: ""` beside a `path` is both;
  - it carries `path` and the server has no migration root. The message names `MIGRATION_SOURCE_ROOT`,
    and the entry also carries `"reason": "migration_source_root_unset"`;
  - its `path` is refused on its spelling, with a message of its own for each case: it is not a non-empty
    string or is absolute; a component starts with `.`, the components `.` and `..` aside; or its
    extension is not `.md`, `.markdown` or `.mdx`, in any letter case;
  - its `path` is refused by the file system. **One identical message** serves every such case: a path
    that leads outside the root, one that does not exist, one that does not name a regular file, one
    whose resolved form breaks the hidden-component or extension rule, and any failure to resolve, open
    or read it. The message names `path`, and tells the caller neither which case applied nor anything
    the file system said;
  - the file is larger than `MIGRATION_FILE_MAX_BYTES` (1,000,000 bytes). The message names `path` and the
    bound;
  - the file is not valid UTF-8. The message names `path` and holds none of the file;
  - `resolved_sources_map` is not a mapping of strings to strings, or one of its values is not an
    acceptable id. The message names `resolved_sources_map` and the shape or the offending key and value;
  - it carries `resolved_references_map`. The message names `resolved_sources_map`;
  - it carries `overwrite`, whatever the value. The message names `overwrite` and `create_artifact`. The
    entry is neither checked for an existing artifact nor written;
  - its `revised` or `verified` is invalid. The message names the field. This is decided before the
    existence check, so the entry fails the same way whether or not its artifact exists.
- Any error `create_artifacts` reports for an entry, in a live call: a missing required key, an invalid
  `id`, `status`, `sources` or `relationships`, a frontmatter `sources:` list the link rewrite cannot
  edit, a removed key (`date`, `timestamp`, `author_role`, `source_artifacts`, `references`), or a failed
  write.
- `configuration_error` — a descriptor without a `description` needs the text model, and none is
  configured. An entry refused for its `path` or `content` keys, or for its file, does not count.
- `credential_error` or `internal_error`, in a live call — the lookup that completes the `last_modified`
  of the entries' sources failed, for a credential fault or for any other cause, throttling included. The
  whole call fails and nothing is written. A target without an indexed vector, not readable or with
  unreadable provenance is not a failure: that source is stored without `last_modified`, unreported.
- `credential_error` — an AWS call raised `CredentialError` during the existence/indexing check
  pass. The check pass dispatches concurrently but decides in original descriptor-index order, so
  the surfaced failure always matches the one a sequential scan would have hit first. A
  `CredentialError` raised during description enrichment is different: it is caught per descriptor
  and recorded as that descriptor's own generation failure, never surfaced as this top-level code.
- `internal_error` — any otherwise unhandled exception. Two failures never surface as this code: a
  non-credential, non-`KeyError` transport failure of one candidate's existence/indexing check, which is
  that candidate's own `check_failed` entry, and any exception raised while resolving, opening or reading
  a `path`, which is that entry's `validation_error`.

**Invariants**

- **`dry_run` defaults to `True`.** An accidental call writes nothing. This is the inverse of the
  usual default and is deliberate: the tool operates on a whole corpus.
- **Bulk migration never overwrites and never updates.** Each candidate's key is checked before the write
  phase; a valid descriptor whose key exists is skipped with no write and no error. Re-running a migration over an
  already-imported corpus is therefore idempotent and non-destructive. A descriptor that asks for an
  overwrite is refused rather than ignored, so a caller still sending the key learns that it has no
  effect.
- **The key checked is the key written.** Both come from one resolution of the descriptor: its `id`
  verbatim, or the id generated from its `type`, `tier`, `title` and `generated`, which is resolved once.
- **The server reads a file only from inside the migration root.** The operator names that directory with
  the `MIGRATION_SOURCE_ROOT` setting (`p15-t88-migration-frontmatter`), which no parameter and no
  descriptor can set or widen. With no root the server reads no file, and it assumes no default.
  - `path` is joined to the root and never resolved against the server's working directory.
  - `..` and every symlink are resolved before the comparison, which is made component by component, so a
    sibling directory whose name begins with the root's is outside. A link that stays inside is followed.
  - The file is a regular one with a Markdown extension and no hidden component, both as spelled and as
    resolved, counted from the root.
  - A `path` refused on its spelling never reaches the file system, and the size and encoding refusals
    are made only for a file that passed every other rule, so no message reveals what exists outside the
    root.
  - The file checked is the file read, and at most one byte past the bound is read.
- **A file's text reaches the caller only as the dry run's rewritten `content`.** No error, other response
  field or log record holds any of it. The descriptor's `path` value is in no response, is not stored and
  is not passed on to `create_artifacts`.
- **The text is the file.** It is the file's bytes decoded as UTF-8, with no newline translation, no
  byte-order-mark removal and no trimming. From there it is handled exactly as inline `content` is.
  Inline `content` has no size bound here.
- **A file is read again by the live call, and no drift is detected.** A file edited since the dry run is
  written as it is at the live call, whatever its description was made from.
- **The source rewrite applies before the existence check and the write, in both `dry_run` modes.** Each
  id in `resolved_sources_map` becomes the full-key link of that id in the server's own write prefix,
  extension `.md`. It replaces every frontmatter `sources:` `resource:` value equal to a map key, quotes
  kept, and the target of every markdown body link whose path equals one. A body link's fragment becomes
  the note `create_artifact` states. Every other byte stays, a `sources:` list whose shape cannot be
  edited is left alone, and rewriting again with the same map changes nothing.
- The links the map does not name are the delegated create's to rewrite, so a dry run does not show that
  part.
- `description` is optional per descriptor. A missing description is generated by the configured
  text model and clipped to the description length bound. Clipping happens in exactly one place,
  never independently at two. An answer that is empty or holds only whitespace is a generation
  failure, exactly as a raising model call is: the descriptor takes the `generation_failed` path
  (Postconditions) and that answer is never used as its description.
- An entry refused for its `path` or `content` keys, or for its file, takes no part in any later step: no
  description is generated for it.
- **An entry's failure is its own.** No per-entry failure aborts the call or changes another entry.
- `artifact_concurrency` bounds **both** the enrichment-phase description semaphore and the
  write-phase semaphore, forwarded to `create_artifacts`.
- Out-of-range `artifact_concurrency` is clamped **silently**, with a top-level `concurrency_warning` in the
  response rather than a rejection.
- The write phase delegates to `create_artifacts`, inheriting the whole create path. It is the one caller
  that opens that function's import channel, so an entry's `verified` is recorded with the create.
- An artifact whose content object exists but which is not actually indexed is not treated as
  already-migrated. It is classified separately and **reported**, with the message naming
  `reconcile_index` as the repair — this tool never writes to, re-indexes, or otherwise repairs
  such an artifact, and running it does not trigger the repair path. The existence check is per
  candidate, not a bulk pre-scan.
- **A candidate's index check is one read by key.** Whether an existing candidate is indexed is answered
  with `GetVectors` on the one vector every indexed artifact holds, so a migration of N files makes reads
  by key, never N scans of the index every team shares. A scan or a filtered query per candidate is the
  regression this forbids.

**Preconditions**

- Each descriptor is a dict of the keys below. An unknown key has no effect, except the removed keys,
  each of which fails its entry.

  | Key | Required | Meaning |
  |---|---|---|
  | `type`, `team`, `project`, `tier`, `title`, `visibility`, `generated` | Yes | As `create_artifact`'s parameters of the same names. |
  | `path` | Exactly one of the two | The document's file: a path relative to the migration root, with POSIX separators. It needs a server that runs beside the files and has a root configured. |
  | `content` | Exactly one of the two | The document's text, inline. |
  | `id` | No | As `create_artifact`'s. Generated when absent. |
  | `description` | No | Generated by the configured text model when absent or empty, then clipped; see Invariants. |
  | `revised` | No | As `create_artifact`'s: the document's own latest revision, `by` and `at` both required. |
  | `verified` | No | The document's own verifications: a list of `{by, at}` blocks, or one such block, both keys required in each. Accepted by no other tool; recorded as `create_artifacts` states for its import channel. |
  | `tags`, `commit_refs`, `sources`, `relationships`, `status` | No | As `create_artifact`'s parameters of the same names, passed through unchanged. |
  | `file_extension` | No | Defaults to `.md`. In a live call, a value not starting with `.` is that descriptor's `validation_error`, with no existence check. |
  | `resolved_sources_map` | No | `{original resource text: declared id}`, built by the caller from the migration's own resolution. It drives the source rewrite; see Invariants. This tool alone consumes it: it is never stored, never passed on and in **no response**, save the error that names an offending key and value. |

- The caller has already applied the exclusion gate — deciding which repository files are eligible
  is not this tool's job. The root bounds what the server can read, not which of its files the operator
  chose.
- A text model must be configured when any descriptor omits `description`.

**Postconditions**

- With `dry_run=True`, returns `{"descriptors": [...]}` with no writes performed — one entry per
  input descriptor, positionally aligned, carrying `index` and the clipped `description`, which is
  absent when that descriptor's generation failed. An entry never echoes the descriptor's `content`
  or any other field the caller submitted, with one exception: a descriptor that carried a non-empty
  `resolved_sources_map` also returns its rewritten `content`, the preview of the source
  rewrite. This is the review surface a caller inspects before committing.
- With `dry_run=False`, returns `{"results": [...]}`, positionally aligned with the input. The entry of a
  descriptor handed to `create_artifacts` is that tool's result for it.
- **A failure listed under Errors for both modes takes the descriptor's own place**: in `dry_run=True` its
  entry in `descriptors` carries `error` and `message` in place of a description preview, and in
  `dry_run=False` it is that descriptor's `results` item. `reason` accompanies them in the unset-root case,
  so that a caller branches on it and not on the message.
- A fault that only the delegated create finds is reported by the live call alone, and not for a candidate
  that was skipped.
- A skipped descriptor's entry is `{"written": False, "skipped": True, "artifact_id": ...}`.
- `skipped_existing` is present only when at least one descriptor was skipped, one entry per skip
  carrying `index`, `artifact_id`, and `title`.
- `skipped_unindexed` is present only when at least one candidate's object exists in S3 with no
  indexed vectors; one entry per such candidate carrying `index`, `artifact_id`, `title`, and
  `message`. Its `results` entry is `{"written": False, "skipped": True, "artifact_id": ...,
  "reason": "unindexed", "message": ...}` — the `reason` is what distinguishes it from a
  `skipped_existing` skip, whose entry carries no `reason` at all.
- `generation_failed` is present, in both `dry_run` and live responses, only when at least one
  descriptor's description generation failed; one entry per failure carrying `index`, `title`, and
  `message`. A generation failure does not abort the call, but the affected descriptor is never
  written with an empty description: in a live run its `results` entry is
  `{"written": False, "skipped": True, "reason": "description_generation_failed", "message": ...}`,
  distinct from the `skipped_existing` reason.
- `check_failed` is present only when at least one candidate's existence/indexing check
  (the `head_object` or the read by key) raised a non-credential, non-`KeyError`
  exception; one entry per such candidate carrying `index`, `artifact_id`, `title`, and
  `message`. Its `results` entry is `{"written": False, "skipped": True, "artifact_id": ...,
  "reason": "existence_check_failed", "message": ...}`. This does not abort the batch — every
  other candidate is still checked and, if eligible, written normally.
- No pre-existing artifact's content, metadata, links, revision history or verifications are modified by
  any run, whatever a later descriptor declares.
