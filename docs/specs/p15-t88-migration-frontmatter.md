---
type: Spec
id: p15-t88-migration-frontmatter
title: T88 — Migration Skill for OKF v0.2 Frontmatter
description: The migrating-to-arkeology skill imports documents written by an OKF producer, such as a spec-driven development framework, with their own id, generated, revised, verified, status, type, sources and relationships. Before any write it stops on duplicate or invalid ids, or on an invalid time on a link target, and shows the operator the keys it never reads, the sources it cannot resolve, the relationship targets no file declares and the dates it guessed, for confirmation. One inline snippet in the skill reads the frontmatter, runs those checks, resolves sources[].resource paths through the target file's own id and prints the finished fields; its tests extract and run that snippet. The server expands each id to a full-key arkeology://artifact/<namespace>/<id>.md link in the structured field and in the content. A producer's verified list, or its single-mapping form, is validated like revised and seeded at create, and create_artifact and create_artifacts accept a document's own revised as migrate_artifacts does but not verified, for now. The skill never shortens or rewrites a declared description, and an entry the server rejects with validation_error is reported with its two ways out and not retried. A source that does not resolve is left unchanged and reported once, to be added later by hand with add_artifact_links. The task starts from the migration-skill group of the backlog's alignment item. A migrate_artifacts descriptor carries exactly one of path and content. The server reads the file a path names, only from inside a directory the operator has configured and never a hidden file, and the skill sends path and never content. Reads take full keys only, so this task changes neither read_artifact, the artifact resource nor Studio.
tags: []
status: stable
okf_version: "0.2"
sources:
  - id: adr
    resource: docs/architecture-decisions/adr-2026-09-25-okf-v02-adoption.md
    title: OKF v0.2 Adoption
    last_modified: 2026-12-22T22:42:24Z
  - id: brainstorming
    resource: docs/brainstorming/brainstorming-2026-09-17-okf-v02-adoption.md
    title: OKF v0.2 Adoption for Arkeology
    last_modified: 2026-12-15T14:22:58Z
  - id: requirements
    resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
  - id: plan
    resource: docs/planning-artifacts/plan.md
    title: Plan Arkeology
    last_modified: 2026-12-22T22:42:24Z
  - id: adr-xref
    resource: docs/architecture-decisions/adr-2026-07-03-artifact-cross-referencing.md
    title: Artifact Cross-Referencing — First-Class references Field, Migration Rewrite, referenced_by Warning
    last_modified: 2026-12-15T09:49:14Z
  - id: spec-t77
    resource: docs/specs/p15-t77-open-type-list.md
    title: T77 — Open Type List
    last_modified: 2026-11-15T19:58:25Z
  - id: spec-t78
    resource: docs/specs/p15-t78-create-update-split.md
    title: T78 — Split Writing into create_artifact / update_artifact; Drop overwrite
    last_modified: 2026-12-22T14:58:42Z
  - id: spec-t79
    resource: docs/specs/p15-t79-provenance.md
    title: "T79 — Provenance: generated / revised; Drop date, author_role, timestamp"
    last_modified: 2026-12-22T14:46:52Z
  - id: spec-t80
    resource: docs/specs/p15-t80-revision-history.md
    title: "T80 — Revision-History Annotation + Shared Compare-and-Swap Append Helper"
    last_modified: 2026-12-22T16:28:38Z
  - id: spec-t81
    resource: docs/specs/p15-t81-lifecycle-status-in-force.md
    title: T81 — OKF Lifecycle status and In-Force Default View
    last_modified: 2026-12-22T13:29:49Z
  - id: spec-t83
    resource: docs/specs/p15-t83-verified.md
    title: "T83 — verified Annotation, add_artifact_verification, and the \"Unverified Since Revised\" Flag"
    last_modified: 2026-12-15T11:27:43Z
  - id: spec-t84
    resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - id: spec-t85
    resource: docs/specs/p15-t85-link-gate-withheld.md
    title: "T85 — Cross-Namespace Gate on sources and relationships, with the {withheld: n} Marker"
    last_modified: 2026-12-15T14:24:35Z
  - id: spec-t87
    resource: docs/specs/p15-t87-supplied-ids.md
    title: T87 — Producer-Supplied id Becomes Artifact Id
    last_modified: 2026-12-15T10:01:45Z
  - id: spec-t89
    resource: docs/specs/p15-t89-schema-resource.md
    title: T89 — Schema Resource Rewrite
    last_modified: 2026-12-22T22:42:24Z
  - id: spec-t90
    resource: docs/specs/p15-t90-store-migration.md
    title: T90 — Store Migration Skill and Command
    last_modified: 2026-12-22T21:27:35Z
  - id: contract-migrate
    resource: docs/contracts/modules/arkeology.tools.migrate_artifacts.md
    title: arkeology.tools.migrate_artifacts
    last_modified: 2026-12-22T14:58:53Z
  - id: contract-write
    resource: docs/contracts/modules/arkeology.tools.write.md
    title: arkeology.tools.write
    last_modified: 2026-12-22T21:27:35Z
  - id: contract-write-artifacts
    resource: docs/contracts/modules/arkeology.tools.write_artifacts.md
    title: arkeology.tools.write_artifacts
    last_modified: 2026-12-22T14:58:53Z
  - id: contract-s3
    resource: docs/contracts/data/s3.artifact.md
    title: s3.artifact
    last_modified: 2026-12-22T21:27:35Z
  - id: contract-annotations
    resource: docs/contracts/data/s3-annotations.artifact.md
    title: s3-annotations.artifact
    last_modified: 2026-12-22T21:27:35Z
  - id: contract-s3vectors
    resource: docs/contracts/data/s3vectors.artifact.md
    title: s3vectors.artifact
    last_modified: 2026-12-22T21:27:35Z
  - id: okf-spec
    resource: https://github.com/GoogleCloudPlatform/open-knowledge-format/blob/main/SPEC.md
    title: "Open Knowledge Format — Specification v0.2 (repository GoogleCloudPlatform/open-knowledge-format, deprecated; OKF is now at open-knowledge-format/open-knowledge-format)"
  - id: spec-t51
    resource: docs/specs/p12-t51-migration-reference-rewrite.md
    title: T51 — Migration Frontmatter Reference Rewriting + arkeology:// Content Rewrite
    last_modified: 2026-11-15T20:28:28Z
  - id: spec-t56
    resource: docs/specs/p12-t56-deterministic-content-reference-rewrite.md
    title: T56 — Deterministic Server-Side Content Reference Rewrite (Frontmatter + Body)
    last_modified: 2026-11-15T20:28:28Z
  - id: spec-t30
    resource: docs/specs/p9-t30-write-artifacts.md
    title: Write Performance Z1 — write_artifacts + migrate_artifacts + P4 Section Truncation
    last_modified: 2026-11-15T20:19:59Z
  - id: spec-t39
    resource: docs/specs/p10-t39-caller-controlled-artifact-concurrency.md
    title: T39 — Caller-Controlled artifact_concurrency on write_artifacts and migrate_artifacts
    last_modified: 2026-11-15T20:19:59Z
  - id: spec-t31b
    resource: docs/specs/p9-t31b-migration-skill-exclusion-gate.md
    title: T31b — Migration Skill Exclusion Gate and ADR Gate Removal
    last_modified: 2026-11-15T20:19:59Z
  - id: backlog
    resource: docs/planning-artifacts/backlog.md
    title: Backlog
    last_modified: 2026-12-16T09:40:02Z
  - id: spec-t31a
    resource: docs/specs/p9-t31a-setting-up-arkeology-skill.md
    title: T31a — Setting-Up-Arkeology Skill
    last_modified: 2026-11-15T20:28:28Z
  - id: spec-t95
    resource: docs/specs/p15-t95-snippet-slimming.md
    title: "T95 — Snippet Slimming: Behaviour Stays in the Project, Mechanics Move to the Server"
    last_modified: 2026-12-22T22:42:24Z
  - id: skill
    resource: plugins/arkeology/skills/migrating-to-arkeology/SKILL.md
    title: Migrating to Arkeology (skill)
    last_modified: 2026-08-27T18:34:42Z
relationships:
  - to: adr-2026-09-25-okf-v02-adoption
    type: implements
  - to: p15-t87-supplied-ids
    type: builds_on
  - to: p15-t84-sources-relationships
    type: builds_on
  - to: p15-t95-snippet-slimming
    type: builds_on
  - to: p15-t79-provenance
    type: builds_on
  - to: p15-t83-verified
    type: builds_on
  - to: p15-t77-open-type-list
    type: builds_on
  - to: p15-t78-create-update-split
    type: builds_on
  - to: p15-t80-revision-history
    type: builds_on
  - to: p15-t81-lifecycle-status-in-force
    type: builds_on
  - to: p9-t30-write-artifacts
    type: builds_on
  - to: p10-t39-caller-controlled-artifact-concurrency
    type: builds_on
  - to: p9-t31a-setting-up-arkeology-skill
    type: amends
  - to: p12-t51-migration-reference-rewrite
    type: amends
  - to: p12-t56-deterministic-content-reference-rewrite
    type: amends
generated:
  by: "axians-architect/claude-opus-5.5"
  at: 2026-10-13T18:53:42Z
revised:
  by: "axians-architect/claude-sonnet-5-5"
  at: 2026-12-22T14:57:13Z
verified:
  - by: "human:mlnrt"
    at: 2026-12-14T16:24:52Z
  - by: "human:mlnrt"
    at: 2026-12-15T14:56:37Z
  - by: "axians-architect/claude-sonnet-5-5"
    at: 2026-12-17T09:34:01Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T11:57:32Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:48Z
---

# T88 — Migration Skill for OKF v0.2 Frontmatter

## TL;DR

`migrating-to-arkeology` imports a document written by an OKF producer — a spec-driven development
framework, for example — with the identity, provenance, lifecycle, type, `verified` list and links
its own frontmatter declares. Before any write, it stops on a duplicate or invalid `id`, or on an
invalid time on a link target, and it shows the operator what the import will leave unread,
unresolved or guess, and each relationship target no file in the migration declares, for
confirmation. It resolves each `sources[].resource` path through the `id:`
the target file declares and sends that id; one inline snippet in SKILL.md does the reading, the
checks and this resolution and prints the finished fields, so the server package carries no twin of
the reader, the checks or the resolver. The server expands the id to the full-key link
`arkeology://artifact/{WRITE_PREFIX}/{id}.md` (T84 R37) in the structured field, and
`migrate_artifacts` rewrites the path to the same full key in the stored content, block and flow
style alike (T84 R38's mechanics). A producer's `verified` list is validated like `revised` and
seeded at create, so no write is followed by a second call. `create_artifact` and `create_artifacts`
accept a document's own `revised` the same way `migrate_artifacts` does. A source that does not
resolve at import is left unchanged and reported once; the operator adds it later by hand with
`add_artifact_links`. The skill passes a declared `description` whole and never shortens or rewrites
it, and a write entry the server rejects with `validation_error` is reported with its two ways out
and not retried.
A `migrate_artifacts` descriptor carries exactly one of `path` and `content`. The skill sends `path`,
and the server reads the file itself, so what is stored is the file and not what the model retyped,
and no document's text is composed into a tool call twice. The server reads a `path` only when it
names a regular Markdown file (`.md`, `.markdown` or `.mdx`) inside the directory the operator configured
as `MIGRATION_SOURCE_ROOT`,
none of whose components is hidden, and refuses it otherwise as that one entry's `validation_error`.
When the setting is unset the skill stops and names it; it never falls back to `content`. The same
task carries four items of backlog item B-20 that change the server and the skill together (section
13, Baseline).
Reads take full keys only, and this task does not change them (FR-23, FR-52, FR-70;
brainstorming-2026-09-17-okf-v02-adoption D28, D40, D43, D44, D46).

## 1. Problem Statement

Today the migration skill reads a house `references:` list, derives every id from type, title and
date, and recovers a `date`. After T76–T87 the server accepts `id`, `generated`, `status`,
`sources` and `relationships`, and producer documents carry exactly those keys. They no longer
carry `references:`. Run against a producer corpus, the skill therefore throws away each frozen
`id`, records the wrong first-authorship time and resolves no links. T79 and T83 also left
two import questions to this task: what happens to a document's `revised`, and to its `verified`
list. Migration is also the first writer of links to Arkeology artifacts into content, and a link
must name its target explicitly: a full key in the importing team's namespace (OKF v0.2 Adoption
ADR, `adr-2026-09-25-okf-v02-adoption`, `### 4. Link fields`). The skill knows the id each target
declares but not the write prefix (R35), so it sends the id and the server writes the full key. Some
of what a run ignores or guesses is invisible today: keys it never reads, sources it cannot resolve,
relationship targets no file declares, dates it falls back on. The operator therefore sees them
before anything is written (R36).

The skill also hands the server the text of every document. It reads each file and puts its whole
text in the descriptor's `content`, twice per document, once in the dry run and once in the write.
No rule compares what it sent with the file, so a dropped paragraph or a tidied table becomes the
stored artifact without a sign, and the model's output is the slow and costly part of the run. The
server can read the file itself, which removes both, but it would then read files that a caller
names, and a document the model has read can steer it to name any file the server can open. The
operator therefore bounds the read (R40, R41), and the server and the skill change together
(R39 to R45; Operator, 2026-12-16).

The six user stories of this spec are kept as labelled examples under the rules they illustrate
(Stories 1 to 4, 6 and 7); all six are P1. The seven decisions taken in this spec keep their numbers
(Decisions 1, 3 to 7 and 9) as labelled **Why** lines on the rules they settle, and the answered
questions keep their numbers (Open Questions items 2 to 7). The rules run R1 to R8, R11 to R15,
R17 to R19, R27, R34 and R35, then R36 to R38 and R39 to R45. A new rule takes the next free number
wherever it sits, so R36 sits in section 3, R37 in section 8, R38 in section 11, R39 to R44 in
section 7 and R45 in section 11. R9 (a create carrying `revised` is
rejected), R20 to R22 (a pass that recorded each verification after the write) and R28 to R33 (a
`linked_from` parameter on `read_artifact`, and the resource and Studio resolving a bare id) were
removed on 2026-12-15. R10 and R16 were folded on the same day into notes under the rules they
follow from (R8 and R37, and R12 and R13), because each restated a consequence of those rules. R23
to R26 were the rules of the `backfilling-references` skill, removed from this task on 2026-11-15.
Those numbers are retired and not reused.

## 2. Rules — Reading frontmatter

### R1 — The migration skill reads frontmatter only through one documented offline snippet, as literal text

The migration skill reads a file's frontmatter only through one documented offline snippet, and the
snippet is the whole implementation: it reads each file, runs the pre-write checks (R3, R4, R36),
resolves each `sources` entry (R12 to R15) and prints the finished fields, which the agent copies
into the descriptor and never composes. The snippet is fenced code in SKILL.md. The server package
holds no twin of it, and the skill ships no script (FR-23).

- Frontmatter is the block from an opening `---` first line to the next `---` line. This is the
  rule `_frontmatter_end_index` already applies. A file without such a block declares nothing.
- The block is parsed with no implicit typing. Every scalar is the literal text in the file with
  its quotes removed: `id: 001` stays `"001"`, and a timestamp keeps its spelling.
- When the block does not parse as YAML or is not a mapping, the file is reported as unreadable.
- **What the skill gives the snippet.** The snippet's input is the list of the migration's entries,
  passed in one go (suggested: one JSON document on standard input). It takes nothing else from the
  skill, and it reads the files that list names and no other file and no Git history. Each entry holds
  `path`, as the manifest records it; `status`; `generated_at`; `artifact_id` where the entry has
  one; and, in Step 3.B, `case_only_confirmed` where the manifest carries it (R4). In Step 3.B every
  value comes from the manifest, and the skill passes every manifest entry whatever its `status`, so
  an operator's edit to `generated_at` is already in the input. In Step 3.A, which keeps no manifest
  (R4), the skill passes every confirmed file with `status: pending` and the `generated_at` it holds
  in memory after R6's chain and the operator's corrections; for the Step 4 report it passes each
  file's own outcome of the run, `written` or `failed`, with the `artifact_id` the result returned.
  The snippet is run only once every entry's `generated_at` is settled (R6), so it is never given a
  missing one.
- In the pre-write pass the snippet prints only each outcome's `kind` and the files involved (R3).
  For the files of a batch it prints one object per file holding the checked fields a descriptor
  takes from the frontmatter (R5), each entry's resolved `sources` and the `resolved_sources_map`
  (R12). Run for the Step 4 report, it also prints the lists R13 names (the unresolved sources, the
  unknown relationship targets, the `written_file_missing` entries and the `target_not_written`
  sources), each computed from its input alone. It is run again for each batch and rebuilds its
  path-to-id index from its input each time, keeping nothing between runs (the note under R12).
- When the snippet cannot start (PyYAML cannot be fetched, for example) or exits with an error of its
  own, the skill stops before any `migrate_artifacts` call, shows the command's error, and never
  reads frontmatter any other way.

**Why (Decision 6 — One snippet, literal text, PyYAML):** `sources` and `relationships` are lists
of mappings, which the stdlib-only fallback cannot parse without becoming a YAML parser. The snippet
therefore runs under `uv run --with pyyaml`, which supplies PyYAML on demand without installing it
in the target repository. Parsing with no implicit typing keeps ids such as `001` and `1.0` exact,
and keeps timestamps as written. An agent that read the YAML itself would lose that literal text
and would replace the duplicate and invalid-id checks with its own comparison, which is why the
snippet's failure stops the run. Resolution is in the same snippet because the snippet is the only
code a migration runs: the skill is installed as a plugin and holds no path to the server's package,
so a resolver there could not be imported from it, and the server never calls one. Left to prose,
resolution is one path join, look-up and timestamp copy per source, by hand, across every document,
and one wrong key is stored for good because content is rewritten at first write only. A script
bundled with the skill would break FR-23, so the code stays inline text and its unit tests extract
and run that text.

Source: FR-23; brainstorming-2026-09-17-okf-v02-adoption D10, D28

### R2 — The migration skill reads only OKF v0.2 keys

The migration skill reads only OKF v0.2 keys. It never reads the house `references:`, `timestamp:` or
`authored:` keys.

**Why (Decision 7 — House keys are not read):** brainstorming-2026-09-17-okf-v02-adoption D42 ships
no aliases, and brainstorming-2026-09-17-okf-v02-adoption D10 makes converting the documents the
producer's job. First authorship falls back to Git history, which FR-23 permits. A file that still
carries one of the three keys is shown to the operator before the first write (R36), because the
import ignores them without a sign.

Source: FR-23; brainstorming-2026-09-17-okf-v02-adoption D10, D28

## 3. Rules — Pre-write checks

### R3 — A duplicate or T87-invalid declared id, a duplicate path, a missing file of an entry still to write, unreadable frontmatter or an invalid time on a link target stops the run before the first `migrate_artifacts` call

When a run is about to make its first `migrate_artifacts` call, the skill first reads every file in
the migration: in Step 3.A every confirmed file, in Step 3.B every manifest entry whatever its
`status`. It stops, writes nothing, and names every file involved, when:

- two or more files declare the same `id`, compared exactly (AC-81), kind `duplicate_id`;
- a declared `id` fails T87's rule, which is reported with T87's message, kind `invalid_id`;
- the file of a manifest entry still to write (`pending` or `failed`, and every file of Step 3.A) is
  missing, kind `missing_file`, or any file's frontmatter is unreadable, kind
  `unreadable_frontmatter`;
- two manifest entries normalise to the same path, kind `duplicate_path`;
- a file that a resolved source names (R12) declares a `generated.at` or a `revised.at` that T79's
  timestamp parser rejects, such as an offset-naive time or a bare date, kind `invalid_timestamp`.

Each outcome of the pre-write pass carries a fixed `kind`, which the snippet decides and prints with
the files involved. The skill decides to stop, ask (R4, R36) or report (R13) on the `kind` alone; the
message text is for the operator. The snippet applies T87's id rule and T79's timestamp rule itself,
since it cannot import `artifact.py`; the one case-table comparison in Testing Approach holds both
copies to the server's. The ways out of a stop are to correct the file or to remove it from the
migration, and a stopped Step 3.B run keeps its manifest.

A manifest entry already `written` whose file is now missing (a file moved or deleted between two
sessions) is not a stop, because nothing is left to write for it. The snippet prints it with kind
`written_file_missing`. The skill lists it once in the Step 4 report, and a source that names it is
left unchanged and reported under R13 with that kind, since the file can no longer be read for its
id. The operator does not have to remove the entry to go on.

Example (Story 3, duplicate or invalid ids stop the run):

- Given two files that both declare `id: plan`, when the skill runs, then it stops before any
  `migrate_artifacts` call and names both files (AC-81). The same happens for a declared id that
  T87 rejects, or a frontmatter block that does not parse.
- Given a file B that another file's source resolves to, and B declares
  `revised: {by: "human:ana", at: 2026-04-02}` (a bare date), then the skill stops before any call
  and names B, kind `invalid_timestamp`.
- Given a resumed Step 3.B run in which a `written` entry's file has been moved since the earlier
  session, then the skill does not stop: the entries still to write are written, and the Step 4
  report lists the moved entry, kind `written_file_missing`. The same missing file on a `pending` or
  `failed` entry stops the run, kind `missing_file`.

**Why (Decision 4 — What stops a run):** A duplicate is AC-81. An invalid declared id is checked
here rather than per entry: every file whose `sources` or `relationships` names that id would also
fail T84's id check, so one bad file would fail many. An unreadable block would silently drop the
file's declared `id`. A link target's declared time becomes the citing entry's `last_modified`
baseline (R15), and T84 R7 requires that to be an offset-aware ISO 8601 timestamp. A value T79's
parser rejects would fail the citing file's entry on the server and name the wrong file, so the pass
stops on the file that holds it. A bad time on a file no source names fails only that file's own
entry, as any value the server rejects does (Boundaries). A missing file stops the run only when
something is still to be written from it: a `written` entry's file is read for the id it declares
and for nothing else, so stopping on it would block a resume with nothing to write, and removing the
entry to get past the stop would turn every source that names it into an unresolved one although its
artifact exists.

Source: FR-23, FR-52, FR-73, AC-81; brainstorming-2026-09-17-okf-v02-adoption D28, D33, D40; adr-2026-09-25-okf-v02-adoption `## Decision`, `### 5. Identity`, "Case-only duplicate ids are accepted."

### R4 — Ids that differ only in letter case continue only on the operator's explicit confirmation

When two or more declared ids differ only in letter case (kind `case_only_ids`), the skill lists them
and continues only on the operator's explicit confirmation. A refusal stops the run before any
`migrate_artifacts` call, with nothing written.

In Step 3.B the skill records a confirmation on the manifest, before the first call: each entry of
the confirmed group gets the field `case_only_confirmed`, holding that entry's declared id as
confirmed. The snippet reads the field from the manifest on every run and lists a group only while
some entry of it lacks the field or holds a different id. A resumed run therefore does not ask again,
and a group that changes (a third id that differs only in case, or an id edited since) is asked
about. Step 3.A keeps no manifest and has no resume, so it records nothing.

Example (Story 3, continued):

- Given `Spec-A` and `spec-a` declared by two files, then the skill lists them and continues only on
  the operator's explicit confirmation.
- Given a Step 3.B run in which the operator confirmed that pair and part of the manifest was then
  written, when the skill is started again on the same manifest, then it does not list the pair. If
  one of the two files has since been changed to declare `SPEC-A`, the pair is listed again.

**Why (Decision 4, continued):** Case-only ids are legal (FR-08), but OKF v0.2 Adoption
(`adr-2026-09-25-okf-v02-adoption`, `### 5. Identity`) names this check as the guard against them.
That is why they need confirmation rather than causing a stop. The pass re-reads every manifest entry
on every run (R3), so without a record the question would come back in every session of one
migration, and a refusal in a later session would leave one id of the pair already written. The
record sits on the manifest because the manifest is where this skill keeps what a run needs to know
about its entries between sessions (`status`, `error`, `artifact_id`, `generated_at`), and it holds
the confirmed id so that an edit to an id withdraws it.

Source: FR-23, FR-73, AC-81; brainstorming-2026-09-17-okf-v02-adoption D28, D33; adr-2026-09-25-okf-v02-adoption `## Decision`, `### 5. Identity`, "Case-only duplicate ids are accepted."

### R36 — Before the first `migrate_artifacts` call, the pre-write pass shows what the import will leave unread, unresolved or guess, and the relationship targets no file declares, and continues only on the operator's explicit confirmation

When the pass over the whole migration (R3) finds none of R3's stops, and before the first
`migrate_artifacts` call, the skill lists the following, naming each file, and continues only on the
operator's explicit confirmation. A refusal stops the run before any call, with nothing written, as
in R4:

- each file that carries a key R2 never reads (`references:`, `timestamp:` or `authored:`), naming
  the key, kind `unread_keys`;
- each source that resolves to nothing (R13), with its reason, kind `not_in_manifest`,
  `target_has_no_id` or `written_file_missing`;
- each `relationships[].to` that carries no `namespace` and names an id that no file in the
  migration declares, compared exactly, naming the citing file and the id, kind
  `relationship_target_unknown`. The entry is never changed. A `to` that carries a `namespace` names
  a team's id space the skill cannot see, so it is not listed. The skill cannot see the store
  either, so a `to` that names an artifact already in the store from outside this manifest is listed
  too. The listing is informational: it never stops the run, and confirming it changes nothing;
- each file whose `generated_at` came from the last rung of R6's chain, today, or from the first
  commit of a shallow clone, naming which, kind `date_fallback`. An operator edit to `generated_at`
  takes the file off this list.

R4's case-only ids and these findings are shown in one prompt, and one confirmation covers them. When
the pass finds none of them, it asks nothing. The unresolved sources and the unknown relationship
targets are listed again, with the artifact keys, in the Step 4 report, beside each other (R13).

The lists other than the dates come from the snippet, from the frontmatter and its input (R1) alone.
The date list cannot: the snippet reads no Git history. It is the skill's own, taken from the Git step that
already derives `generated_at` (R6), which records the rung each file's value came from. A clone is
shallow when `git rev-parse --is-shallow-repository` says so; its first commit is then only the oldest
commit the clone holds, so the date may be later than the file's true first authorship.

Example:

- Given a file still carrying `references:`, a source naming an excluded path, and a file with no
  Git history, when the skill is about to start, then it names all three in one list and writes
  nothing until the operator confirms.
- Given a file whose `relationships` holds `to: old-plan` while no file in the migration declares
  `old-plan`, then the list names the file and `old-plan`, kind `relationship_target_unknown`, and the
  artifact is stored with the relationship as written.

**Why:** Each is a silent loss, a guess or a link nobody has checked. R2 ignores the three keys and
R13 leaves an unresolved source as written, and a fallback date becomes the artifact's
first-authorship time and, for a generated tier-2 id, its day anchor. A relationship is carried
unchanged (R5), which FR-52 requires, so one whose `to` names an id that no file in the migration
declares is stored without a word, while a source in the same state is reported; an operator who read
an empty list of unresolved sources would take it to cover both link fields. An artifact that exists
is never re-imported (the note under R8), so after the write only a hand edit puts any of them right.
Showing them once, before the first call, with the confirmation R4 already uses, costs the operator
one answer and lets them fix the producer's files first. The unresolved sources and the unknown
relationship targets are computed from the snippet's input and the declared ids (the note under R12),
so they are known before any write.

Source: FR-23, FR-52, AC-58; brainstorming-2026-09-17-okf-v02-adoption D10, D28, D40, D43

## 4. Rules — Descriptor fields

### R5 — Each descriptor key comes from the frontmatter as this table states

| Descriptor key | Source |
|---|---|
| `id` | Frontmatter `id`, verbatim. Omitted when not declared, so the server generates one (T87) |
| `type` | Frontmatter `type`, verbatim, proposed in the classification table. The filename and path rules apply only to files without one. The tier comes from the row of the skill's Pass 1 or Pass 2 table (Step 2c) that names the type, otherwise from Pass 3 judgment. The operator may correct any row in the Step 3 classification table |
| `generated` | `by`: frontmatter `generated.by`, otherwise `process:migrating-to-arkeology`. `at`: the entry's `generated_at` |
| `revised` | Frontmatter `revised`, verbatim (see "Imported `revised`") |
| `status` | Frontmatter `status`, verbatim. Any value except the three OKF values fails that entry on the server with T81's message. The skill reports it and never maps or drops it (R38) |
| `relationships` | Frontmatter list, verbatim, with no `namespace` added: a `to` without one lies in the importing team's own namespace |
| `sources` | Frontmatter list after resolution (R12 to R15), as the snippet prints it |
| `verified` | Frontmatter value, verbatim: a list, or the one `{by, at}` mapping OKF allows in its place (R7, R37). Omitted when not declared |
| `title` | Frontmatter `title`, verbatim, as the snippet prints it. When not declared, built as the skill builds it today: the first `# H1` heading, then the cleaned filename |
| `description` | Frontmatter `description`, verbatim and whole, however long (see "A declared `description`" below). When not declared, as today: written in context in Step 3.A, left empty in Step 3.B for the server to generate |
| `tags` | Frontmatter `tags`, verbatim. Omitted when not declared |
| `file_extension` | `.md` for a file that declares an `id`, whatever its own markdown extension (see "A file with a declared `id`" below). Otherwise the file's own extension, as today |
| `path` | The file's path relative to the directory `MIGRATION_SOURCE_ROOT` names (the project directory), with POSIX separators, as the manifest records it. It takes the place of `content`, which the skill never sends (R39, R45) |

Every descriptor key not in this table (`visibility`, `team`, `project` and `tier`) is
built as the skill builds it today, in 3.A1 and 3.B1.

**A declared `description` is never changed by the skill.** The skill passes it whole. It neither
truncates nor rewrites it, and no model call is added for it. The server clips a description over
the 280-character bound (FR-09), silently on a live call (FR-26). So that the cut is seen before
anything is written, an entry whose declared description is over the bound goes through the dry run,
where the server shows the clip, and is not skipped from it as an entry whose description is within
the bound is. The snippet prints for each declared description whether it is over the bound, since
the agent does not count characters. In Step 3.B the dry run of 3.B3 includes such an entry. Step
3.A has no dry run of its own, so one `dry_run=True` call over just those entries precedes the
confirmation of 3.A2. Neither calls a text model: each descriptor carries its description. The skill
keeps the declared text and shows the operator, for each such entry, the clipped text the dry run
returned beside the declared length. The operator may replace the declared value with a shorter
one, in the manifest in Step 3.B and in the confirmation reply in Step 3.A, where there is no
manifest. What the descriptor carries at the live call is clipped there if it is still over the
bound.

**A file with a declared `id` is written with `file_extension` `.md`**, whatever its own markdown
extension (`design.markdown`, `guide.mdx` and `NOTES.MD` included). A bare id, in a source or a
relationship, names `{namespace}/{id}.md` (T84 R12, R37), and T87 R5 stores a file at
`{WRITE_PREFIX}/{id}{file_extension}`, so the one extension that lets every link to the file open it
is `.md`. A file that declares no `id` keeps its own extension: no link names it by an id it
declares. Other artifact formats are not handled by this task (backlog item B-23). The server reads
a file by `path` only when its extension is `.md`, `.markdown` or `.mdx`, in any letter case (R41), so
every markdown extension this rule names can be migrated.

Example (Story 1, a producer document keeps its identity and provenance):

- Given `docs/adr/okf.md` declaring `id: ADR-005.okf-adoption`, `type: ADR`, `status: stable`,
  `generated: {by: "axians-architect/x", at: 2026-03-01T10:00:00Z}` and
  `revised: {by: "human:ana", at: 2026-04-02T08:00:00Z}`. When it is migrated, then it is stored at
  `{WRITE_PREFIX}/ADR-005.okf-adoption.md`. `read_artifact` returns that type, status, `generated`
  and `revised`, and `revision_history` is those two entries in that order (FR-73;
  brainstorming-2026-09-17-okf-v02-adoption D28, D35, D37).

Example (a declared `description` over the bound):

- Given a file declaring a 400-character `description` in a 12-file migration, when the skill
  reaches the dry run, then that entry is sent through it with its declared text and the operator is
  shown the 280-character text the server returned beside the declared length. The manifest still
  holds the 400 characters. If the operator shortens the manifest value to 200 characters, the live
  call stores those 200.

Example (a declared id on a file whose extension is another spelling of `.md`):

- Given `docs/design.MD` declaring `id: design`, and another file whose `sources` names it,
  when they are migrated, then the descriptor for `design.MD` carries `file_extension` `.md`,
  the artifact is stored at `{WRITE_PREFIX}/design.md`, and the citing file's source,
  `arkeology://artifact/{WRITE_PREFIX}/design.md`, opens it.

Source: FR-23, FR-26, FR-70, FR-73; brainstorming-2026-09-17-okf-v02-adoption D9, D22, D28, D35, D37

### R6 — `generated_at` is the first available of the declared time, a filename date, the first commit or today, unless the operator edits it

`generated_at` (manifest field in Step 3.B, held in memory in Step 3.A) is taken from the first
available of:

1. the frontmatter `generated.at`, verbatim;
2. a `YYYY-MM-DD` in the filename;
3. the file's first commit, for **both** tiers;
4. today.

Every value except the first is written as `<day>T00:00:00Z`. An operator edit to `generated_at`
takes precedence. The skill records which rung each file's value came from, so that R36 can show the
files that fell to rung 4, or to rung 3 in a shallow clone.

Example (Story 1, continued):

- Given a file with no frontmatter and no date in its name, when it is migrated, then its id is
  generated (T87). Its `generated.at` is the file's first-commit day at `T00:00:00Z` and
  `generated.by` is `process:migrating-to-arkeology` (FR-23;
  brainstorming-2026-09-17-okf-v02-adoption D9).

**Why (Decision 7, continued):** The first commit replaces the tier-3 last-commit rule, because
`generated` means first authorship (brainstorming-2026-09-17-okf-v02-adoption D9). Tier-3 ids are
date-independent, so no id changes.

Source: FR-23, FR-26, FR-73; brainstorming-2026-09-17-okf-v02-adoption D9, D22, D28, D35, D37

### R7 — The skill passes a declared `verified` value in the descriptor verbatim

The skill puts the frontmatter `verified` value in the descriptor exactly as the file declares it: a
list, or the one `{by, at}` mapping OKF allows in its place. It never filters, reorders, drops or
repairs an entry, and never records a verification in a second call. The server validates the value
and seeds it at create (R37).

**Why:** T83 R19 redirects a write-time `verified` everywhere except this import path, which T88
opens (R37). The skill therefore has nothing to decide about a producer's verifications, which keeps
Boundaries' "never repair a value" whole. That includes an element with no `at`: the skill does not
drop it, and the server fails that file's entry (R37), so the operator corrects the file and runs
again, as for an imported `revised` the server rejects (Operator, 2026-12-15). Dropping a
verification in the skill would repair a value, which Boundaries forbids, and the cost of the
decision is that one malformed element blocks one file until it is fixed.

Source: FR-70; brainstorming-2026-09-17-okf-v02-adoption D41, D44, D46

## 5. Rules — Imported `revised`

### R8 — A create that carries `revised` validates it, writes it at create and seeds the history

When `create_artifact`, a `create_artifacts` descriptor or a `migrate_artifacts` descriptor carries
`revised`, the system requires both `by` and `at` and validates them with T79's provenance-block
resolver, with no clock fallback. It then writes `revised` at create alongside `generated` and seeds
`revision_history` with `[generated, revised]`. `revised_by` and `revised_at` are written to S3
object metadata and to every vector of the artifact, in T79's canonical form, by the same projection
an update uses. An invalid block fails the call for `create_artifact` and only that entry for a bulk
descriptor, with `validation_error` naming the field. A create that carries no `revised` is
unchanged: no `revised_*` key, and `[generated]` as the history (T80 R4).

FR-69 and FR-72 as reworded on 2026-12-15 state this: `revised` is absent until the first update
unless the artifact is created carrying the document's existing latest revision, and the history of
a document created that way starts with its first authorship and that revision. R8 therefore amends
no requirement text. It does amend T80 R4 and R7, which leave exactly `[generated]` after a create.

**Note:** A `skipped_existing` artifact is never re-imported, so its stored `revised` is never
touched. This follows from the `migrate_artifacts` contract line "No pre-existing artifact …
modified", and the test that a re-run leaves `revised` unchanged is under step 5 of Testing Approach.

**Order and dry run:** the validation of `revised` runs before the existence check, which is a
storage call, and in both `dry_run` modes. A descriptor with an invalid `revised` therefore fails its
entry with `validation_error` naming `revised`, in the place and shape R17 gives, whether or not the
artifact already exists, and a dry run reports that failure as the live call does. A valid descriptor
for an existing artifact is `skipped_existing`, as before. The existing artifact is untouched in
every case.

**Why (Decision 1 — A create carries `revised`, T79 hand-off):** The alternative is to accept
`generated` only. A source's effective time would then be its first authorship, earlier than every
baseline a producer-written citation captured. Every imported citation would read as fresh, so all
staleness that existed in Git before import would be lost. Studio would order every imported living
document by its creation date, and T83's flag could never be raised until a first update. Accepting
`revised` keeps every baseline comparing exactly as it did in Git. T90 R18
(`p15-t90-store-migration`) writes a carried-over `revised` in the same way. The rule sits on every
create rather than on `migrate_artifacts` alone: provenance is the owner's own assertion (T79 R3,
Why), and T79 already lets any create supply a past `generated.at`, so a second create path that
differed in one field would restrict nothing. It would also tell an agent creating one
already-revised document to call `update_artifact`, which cannot create it. See Open Questions,
item 2.

**Open Questions item 2 — Resolved 2026-10-13 — FR-69 reworded.** The operator accepted importing
`revised`; FR-69 then read "absent until the first update, unless the artifact is imported with the
document's existing latest revision", and since 2026-12-15 it reads "unless the artifact is created
carrying the document's existing latest revision". *Original question:* FR-69 wording. Decision 1 imports
`revised` at create. FR-69 says `revised` is "absent until the first update". *Recommended:* clarify
the row through `writing-requirements`, for example "absent until the first update, unless imported
with the document's existing revision". If the operator prefers the literal reading instead, drop
"Imported `revised`" and its tests. Imported citations then lose all pre-import staleness, as
Decision 1 describes.

Source: FR-20, FR-69, FR-72; brainstorming-2026-09-17-okf-v02-adoption D19, D35

### R9 — Retired

Retired on 2026-12-15: a create that carries `revised` is accepted on every create path (R8), so no
rule rejects it. The number is not reused.

### R10 — Retired

Retired on 2026-12-15: its sentence is now a note under R8 and under R37, because it restates a
consequence of the `migrate_artifacts` contract. The number is not reused.

## 6. Rules — Source resolution

### R11 — A URL or `arkeology://` `resource` is left unchanged

For each frontmatter `sources` entry, the skill leaves an `http(s)://` or `arkeology://`
`resource` unchanged.

Source: FR-52, AC-58; brainstorming-2026-09-17-okf-v02-adoption D40, D43

### R12 — A path that names a manifest entry declaring an `id` resolves to that id, sent as `arkeology://artifact/<id>` and in `resolved_sources_map`

For any other `resource`, the snippet joins `./` and `../` paths against the citing file's directory
and applies today's bounded normalisation: backslashes to forward slashes, then a leading `./` or a
single leading `/` stripped (adr-2026-07-03-artifact-cross-referencing D6). The server's content
rewrite applies the same rule to body-link targets and to the map's keys (R19). When the result is
the path of a manifest entry whose file declares an `id`, the snippet:

- sets `resource` to `arkeology://artifact/<id>`, the bare form every write path accepts on input.
  The server expands it to the full key `arkeology://artifact/{WRITE_PREFIX}/<id>.md` (T84 R37), so
  neither the snippet nor the skill builds a full key;
- adds `{original resource text: declared id}` to the entry's `resolved_sources_map`. The server
  turns each declared id into the same full key when it rewrites the content (R17 to R19).

The agent copies the printed `sources` and `resolved_sources_map` into the descriptor and resolves
nothing itself.

Example (Story 2, sources resolve through the target's own `id:`):

- Given A listed before B in the migration. A's `sources` has a label-`b` entry with
  `resource: docs/specs/new-name.md` and no `last_modified`, a URL entry, and an entry pointing at
  an excluded path. B lives at `docs/specs/new-name.md` but declares `id: old-name`. When the
  migration runs:
  - A's first source becomes `arkeology://artifact/{WRITE_PREFIX}/old-name.md` in both the
    structured field and the stored frontmatter, with label `b` and its title unchanged. Only the
    structured field gains `last_modified`, set to B's `revised.at` as B's descriptor carries it; the
    stored frontmatter gains no `last_modified` line (R18);
  - the URL and excluded-path entries are byte-identical;
  - A's `relationships` equal its frontmatter list, with no `namespace` added (AC-58).

**Why:** The skill knows the id a target declares but not the write prefix (R35), and every stored
link is a full key in the importing team's namespace (OKF v0.2 Adoption ADR `### 4. Link fields`).
Sending the id and letting the server make the key keeps one function making it, so the structured
field and the content cannot disagree. The key the server builds from a bare id ends in `.md`, and
R5 writes every file that declares an `id` as `.md`, so the key the link names is the key the target
is stored under.

**Note:** Resolution depends only on the snippet's input and the ids the files declare, so write
order and session never change its result. The snippet therefore rebuilds its path-to-id index from
its input on every run and needs no state kept between runs. The test that shuffling the input
gives the same output belongs here.

Source: FR-52, AC-58; brainstorming-2026-09-17-okf-v02-adoption D40, D43; adr-2026-09-25-okf-v02-adoption `### 4. Link fields`

### R13 — A target that is not a manifest entry, or declares no `id`, leaves the entry unchanged and reported once

When the result names no manifest entry (an excluded, never-migrated or missing target, kind
`not_in_manifest`), a target that declares no `id` (kind `target_has_no_id`) or a `written` entry
whose file is now missing and so cannot be read for its id (kind `written_file_missing`, R3), the
snippet leaves the entry unchanged and prints it with that kind. R36 shows it before the first write,
and the skill lists it once in the Step 4 report with that reason. A source left unresolved is added
later by hand with `add_artifact_links`.

Each report line names the citing file and the entry text, and, once written, the citing artifact's
key and, when the target was migrated, the target's key, so the call can be copied. Each key is the
manifest entry's `artifact_id`, which Write Performance Z1 R16 (`p9-t30-write-artifacts`) records.
The original path entry and the stored content stay as written; the hand call adds a resolved entry
beside the path entry, and does not complete it.

**Note:** As the note under R12 says, resolution depends only on the snippet's input and the declared ids.
The report is therefore computed by the snippet from them, not accumulated while writing, so a run
that spans sessions reports every entry, including those written in an earlier session, by running
it again, and R36 can show the same list before any write.

Beside this list the Step 4 report lists each `relationships[].to` of kind
`relationship_target_unknown` (R36), naming the citing file, the citing artifact's key once written,
and the id. It is computed from the snippet's input and the declared ids in the same way, and is
informational: the skill cannot see the store, so a listed id may name an artifact that exists there.
The report also lists each `written_file_missing` entry (R3) once.

The Step 4 report also lists each resolved source whose target entry, in the snippet's input (R1),
has a `status` other than `written`, kind `target_not_written`. That covers a target that failed and
was abandoned. A target removed from the migration after the citing file was written is no longer in
the input, so a source naming it is unresolved and listed as `not_in_manifest`. The entry names the
citing file, the citing entry's `artifact_id` once it is written, and the target's path and declared
id. It gives no target key, because a key is recorded only when an entry is written and the snippet
never builds one (R35). The snippet prints the list from its input alone, like the unresolved
sources, so it needs no stored state and no server change. Such a source is a link to an artifact
that does not exist. The citing artifact is left as written, and the operator either writes the
target or removes the entry by hand.

**Why (Decision 3 — A target without `id:` does not resolve):** FR-52 resolves a source by the id
the target declares. Under brainstorming-2026-09-17-okf-v02-adoption D10 the producer's OKF
migration gives every document an `id:` before import. Falling back to a generated id would bring
back the title-derived path-to-id map that OKF v0.2 Adoption (`adr-2026-09-25-okf-v02-adoption`,
`## Alternatives Considered`, Identity and types) rejects as "wrong across file renames".

Source: FR-52, AC-58; brainstorming-2026-09-17-okf-v02-adoption D40, D43; p12-t51-migration-reference-rewrite R6

### R14 — Resolution never reads an excluded path or uses `sources[].id`, and keeps every other key and the entry order

The skill never reads an excluded path and never uses `sources[].id` to resolve. It keeps every
other key and the order of entries.

Source: FR-52, AC-58; brainstorming-2026-09-17-okf-v02-adoption D40, D43

### R15 — A resolved entry with no `last_modified` gets the target descriptor's effective time

When a resolved entry has no `last_modified`, the skill sets it to the effective time on the
target's own descriptor: `revised.at`, otherwise `generated.at`, copied as the descriptor carries it
with no change of spelling (T84 stores a supplied `last_modified` as supplied). The snippet takes
`revised.at` from the target file's frontmatter, and `generated.at` from the target entry's
`generated_at` in its input (R1). That is the file's declared `generated.at` verbatim when it
declares one (R6, first rung), and otherwise the first available later rung or the operator's edit,
so the value never depends on write order or on a Git read the snippet does not make. The value goes
in the structured field only; the stored content keeps no baseline (R18).

**Why (Decision 5 — The skill fills `last_modified`):** In one batch, writes run concurrently.
T84's server-side fill would therefore depend on whether the target already existed, and FR-52
requires the result not to depend on order. The target's own descriptor holds the value it is
imported with, which is brainstorming-2026-09-17-okf-v02-adoption D40's "current revision time".

Source: FR-52, AC-58; brainstorming-2026-09-17-okf-v02-adoption D40, D43

### R16 — Retired

Retired on 2026-12-15: its sentence is now a note under R12 and under R13, because it restates what
R12 and R13 already say by reading only the manifest and the declared ids. The number is not reused.

## 7. Rules — The descriptor's text in `migrate_artifacts`: the file read and the content rewrite

R39 to R44 are the file read. They run first, in both `dry_run` modes, because a descriptor that names
a file has no text until the server has read it. R17 to R19, the content rewrite, then apply to that
text as they apply to inline `content` (R43).

### R39 — A `migrate_artifacts` descriptor carries exactly one of `path` or `content`

When a `migrate_artifacts` descriptor carries both `path` and `content`, or neither, the system fails
that entry with `validation_error` naming both keys, `path` and `content`, in both `dry_run` modes and
in the place and shape R17 gives its failure. Every other entry is handled as usual. A descriptor
carries a key when the key is present, whatever its value, so a `content` of `""` beside a `path` is
both keys. A descriptor with `content` and no `path` is what it was: the text it carries is the text
stored. `path` is a key of `migrate_artifacts` alone: `create_artifact`, `create_artifacts`,
`update_artifact` and `update_artifacts` read no file and give `path` no meaning.

Example (Story 7, the server reads the file):

- Given a descriptor carrying `path: docs/adr/okf.md` and a `content`, then that entry fails with
  `validation_error` naming `path` and `content`, and no file is read. A descriptor carrying neither
  fails the same way.

**Why:** Inline `content` stays for a caller with no files, a server that does
not run beside them (R44). Accepting both keys would make the stored text depend on which one the
server trusted, and neither leaves nothing to store. Only `migrate_artifacts` gets the path form: each
tool that took it would be one more place where a steered model could name a file.

Source: FR-26, NFR-18; Operator, 2026-12-16

### R40 — `MIGRATION_SOURCE_ROOT` names the one directory the server reads migration files from, and only the operator sets it

The optional setting `MIGRATION_SOURCE_ROOT` names an absolute directory. The operator sets it in the
server's environment: no tool takes it as a parameter, no descriptor carries it, and the model never
sets it. It is set in the `arkeology` entry of the project's own client file (a client with no project file, such as Claude Desktop, takes it in its own `arkeology` entry, by hand, R45) and never in the `.env` of
the Arkeology installation, because that file reaches every client launched from the installation, the
Claude Desktop entry and every project set up before this release included, and would give them a root
that R45's stop is meant to make the operator choose (decided by the operator on 2026-12-22). The rule is
documentation only: the server cannot tell where a setting's value came from, and no check is added for
it. Like every setting it is validated when the settings load, before the startup checks: a value
that is not an absolute path, a path that does not exist, a path that is not a directory, or an empty or
whitespace-only value stops the server from starting, with a message naming `MIGRATION_SOURCE_ROOT`.
The root that paths are compared with is that directory with every symlink resolved, fixed when the
settings load.

When the setting is unset the server reads no file for a migration. A descriptor carrying `path` then
fails its entry with `validation_error` naming `MIGRATION_SOURCE_ROOT`, in both `dry_run` modes and in
the place and shape R17 gives its failure, and that entry also carries `reason:
"migration_source_root_unset"`, so that the skill branches on `reason` and not on the message (R45).
A descriptor carrying `content` is not affected.

Example (Story 7, continued):

- Given `MIGRATION_SOURCE_ROOT=/work/proj`, an existing directory, then the server starts. Given a
  relative value such as `docs`, a path that does not exist, a path that is a file, or `""`, then it
  refuses to start and the message names `MIGRATION_SOURCE_ROOT`.
- Given the setting unset and one call holding a descriptor with `path` and a descriptor with
  `content`, then the first entry fails naming `MIGRATION_SOURCE_ROOT` with that `reason`, and the
  second is processed as it always was.

**Why:** The setting is the one authority over what the server may read for a
caller. A tool parameter or a descriptor field would hand that authority to whoever composes the call,
which is the model, and a document the model has read can steer it. An unset root means no path form,
not a default root such as the working directory: the working directory of a stdio server is whatever
the client chose, so a default would make the readable surface depend on where an editor was opened.
The server falls back to nothing when the setting is absent, and the skill does not fall back to
`content` either (R45): this repository takes no fallback path to work around a missing requirement,
and fails fast instead (AGENTS.md, Non-Negotiable Rules).

Source: FR-26, FR-07, NFR-03, NFR-18; Operator, 2026-12-16

### R41 — The server reads a `path` only when it names a regular Markdown file inside the root with no hidden component, and every refusal that depends on the file system carries one message

`path` is relative to the root: the server joins it to the root R40 fixes and never resolves it against
its working directory. The server reads a descriptor's `path` only when all of the following hold.
Otherwise that entry fails
with `validation_error` naming `path`, in both `dry_run` modes and in the place and shape R17 gives
its failure, and no other entry is affected. The first three are decided from the text of `path`
alone, each with a message of its own:

1. `path` is a non-empty string and is not absolute.
2. No component of `path` starts with `.`. The components `.` and `..` are not names: they are
   resolved, so `docs/../docs/a.md` has no hidden component and `docs/../.env` has one.
3. Its extension is `.md`, `.markdown` or `.mdx`, compared without regard to letter case.

The other three are decided against the file system:

4. After resolving `..` and every symlink, the path lies inside the root. Inside means the root is an
   ancestor directory of the resolved path, compared component by component and never as a string
   prefix, so `/work/proj-other/a.md` is not inside `/work/proj`.
5. The resolved path names a regular file, not a directory, a device, a named pipe or a socket. This
   is decided before the file is opened, so a named pipe never blocks the server.
6. Rules 2 and 3 hold again for the resolved path, counted from the root: a link `docs/readme.md` that
   leads to `.env` or to `notes.txt` inside the root is refused. Components are counted from the root,
   so a root that itself sits below a hidden directory refuses nothing for that reason.

A path that cannot be resolved or opened at all (a NUL character, a lone surrogate, a loop of links, a
component that is a file where a directory is needed, a name too long for the file system, a file that
is missing or unreadable, a root that has since disappeared) is refused as rules 4 to 6 are, and so is a
read that fails after the open. Every exception raised while resolving, checking, opening or reading a
`path` fails only that entry with the shared message: none reaches the tool's catch-all, which would
answer the whole call `internal_error` with the exception's text and leave the other entries
unprocessed. Rules 4, 5 and 6 and every such failure carry **one identical message**. It names `path`, holds nothing the file system
said, and does not tell which of them applied, so a caller cannot tell a file that exists outside the
root from one that does not, or a file from a directory. The checks run in the order above. A `path`
refused on its spelling (rules 1 to 3) never reaches the file system, and the size and encoding
refusals of R42 are decided only for a file that has passed rules 4 to 6, so they say nothing about a
file outside the root.

Example (Story 7, continued), with the root `/work/proj`:

- `docs/a.md` and `docs/../docs/a.md` are read, and so are `docs/NOTES.MD`, `docs/design.markdown`
  and `docs/guide.mdx`.
- `../secret.md` (a file that exists outside the root) and `../nothing.md` (one that does not) fail
  with the same message, and so does `docs/link.md`, a link to a file outside the root, and
  `docs/data.md`, a directory.
- `/etc/hosts.md` fails as absolute. `.env.md`, `docs/.git/config.md` and `docs/../.env.md` fail as
  hidden. `docs/a.txt` fails on its extension.
- `docs/readme.md`, a link to `docs/.draft.md` inside the root, fails under rule 6.
- `docs/alias.md`, a link inside the root to `docs/a.md`, is read, so a rule that refuses every link is
  wrong.
- A loop of two links, `docs/a.md/b.md` (where `docs/a.md` is a file), a component of 5,000 characters, a
  `path` holding a lone surrogate and a socket named `x.md` each fail with the same message, and the
  other entries of the call are processed.
- Given the server's working directory is another directory that holds its own `docs/a.md`, then
  `docs/a.md` names the root's file and not that one.

**Why (the single message and the `reason` code of R40 were decided by the operator on 2026-12-22):** A
document the model has read can steer it to name any path the server can open, and the server runs with
the developer's own file permissions. Confinement to the root, `..` and links resolved before the
comparison, no hidden component (`.env`, `.git`, `.aws` and the like), a Markdown extension and the size
bound of R42 leave a steered model able to reach only the Markdown that the operator's own project
directory holds. Three different messages for "outside the root", "does not exist" and "not a regular
file" would answer "does this file exist?" for every path on the machine, so they say one thing. The
extension list is `.md`, `.markdown` and `.mdx`, as the operator confirmed on 2026-12-16: all three are
Markdown, none widens the read to a credential or a binary, and R5 already stores a file with a declared
`id` as `.md` whichever of them it came in. Other formats are out of scope here (backlog item B-23).
**Residual reach:** the root bounds what the server can read, not which of its files the operator chose
to migrate. The exclusion gate stays the skill's (`p9-t31b-migration-skill-exclusion-gate`), so a
steered model could still name a `.md` file of the project that the operator excluded, and the server
would store it in the operator's own namespace. The skill sends only the paths of files the operator
confirmed (R45), and the server cannot check that.

Source: FR-26, NFR-18; Operator, 2026-12-16

### R42 — The stored text is the file's bytes decoded as UTF-8, within a size bound, and the file checked is the file read

When R41 holds, the server reads the file. A file larger than `MIGRATION_FILE_MAX_BYTES` (a fixed
constant of 1,000,000 bytes that this task adds, in `src/arkeology/tools/migrate_artifacts.py`, as the
operator confirmed on 2026-12-16) fails the entry
with `validation_error` naming `path` and the bound in bytes, and the server reads no more than one
byte past the bound, so a file is never held whole in memory to learn that it is too large. A file
that is not valid UTF-8 fails the entry with `validation_error` naming `path` and saying the file is
not UTF-8, with no part of its bytes in the message. The text is the bytes decoded as strict UTF-8 and
nothing more: no newline translation, no byte-order-mark removal, no trimming, so what is stored is the
file. The server opens the resolved path once and checks that open file for being regular and for its
size, so it reads the file it checked; if the resolved path has turned into a link by then, the open
fails and the entry is refused with R41's message.

Example (Story 7, continued):

- Given a file of exactly `MIGRATION_FILE_MAX_BYTES` bytes, then it is read. Given one a byte longer,
  then its entry fails naming `path` and the bound.
- Given a Latin-1 file holding a byte that is not UTF-8, then its entry fails naming `path`, and the
  message holds none of the file.
- Given a file with CRLF line endings, then the stored text keeps them.

**Why:** The write path enforces no bound on content: the metadata budgets and
the embedding limits clip what is embedded or indexed and never what is stored, and inline content is
bounded in practice by what a model can emit. A file the caller names has no such bound and is read by
the server, so the server bounds it. An artifact the server cannot decode, or silently re-encodes,
would not be the file, which is what reading it on the server is for. The bound applies to the path form
only: inline `content` stays unbounded, which the operator confirmed on 2026-12-16, and bounding every
write would change the write path and belongs in its own task.

Source: FR-26, NFR-18; Operator, 2026-12-16

### R43 — The text the server read is handled as inline `content` is, in both `dry_run` modes, and nothing checks it against a later edit

Once read, the text is the descriptor's `content` for every later step, and `path` is removed:
description generation, with the prompt bounded as `p9-t30-write-artifacts` R10 bounds it, the
clip, the `resolved_sources_map` rewrite (R17 to R19, and the T56 rules they apply) in both `dry_run`
modes, the existence check and the write all see that text and see no `path`. `path` never reaches
`write_artifacts`, the `Artifact` model, stored metadata, a vector, an annotation or any response.

`dry_run=True` reads the file and returns the entry that Baseline item (a) gives: `index`,
`description`, and the rewritten `content` only for a descriptor whose `resolved_sources_map` is
not empty. `dry_run=False` reads the file again. An entry that fails R39 to R42 takes no part in the
later steps: no description is generated for it, it does not count towards the check that a text model
is configured when a description is missing, and every other entry goes on.

**There is no hash and no drift detection** (Operator, 2026-12-16). A file edited between the dry run
and the write is written as it is at write time, whatever the description the manifest holds was made
from, and this is accepted: the operator ruled out a content hash and the comparison it would need.

Example (Story 7, continued):

- Given a descriptor carrying `path` and a non-empty `resolved_sources_map`, then the dry run returns
  its entry with `content` already rewritten, and the live call stores that rewritten text, the same
  text the same descriptor would store with the file's text inline.
- Given a dry run over a file, the file then edited, and the live call, then the artifact holds the
  edited text and the description from the dry run.
- Given a 15-descriptor batch with one `path` that R41 refuses, then the dry run previews 14 entries
  and puts the refusal at its `index`, and the live call writes 14 and reports it.

**Why:** One path from text to storage means the rewrite and every rule on
`content` apply to a file exactly as to a caller's text, with no second implementation to drift. A
content hash that would let the skill detect an edit between the dry run and the write was considered,
and the operator ruled it out. The cost is the accepted case above.

Source: FR-26, FR-52; Operator, 2026-12-16

### R44 — A file's text appears nowhere but in the dry-run field, and the path form works only when the server runs beside the files

The text read from a file appears in no response, error message or log record except the rewritten
`content` field of a dry-run entry (R43). An error names `path` and what is wrong with it, never a
part of the file. The server logs to stderr only (AGENTS.md, Non-Negotiable Rules).

The path form works only when the server runs beside the files: a stdio server on the developer's
machine, whose `MIGRATION_SOURCE_ROOT` names the project directory the skill reads. A server that runs
elsewhere has the setting unset (R40), and its callers send inline `content`. The migration skill
needs a server that runs beside the files (R45).

**Why:** A file read on the server is the one place where the server holds text the caller never sent.
Keeping it out of messages and logs keeps it out of every channel that outlives the call. The vision's
operating context is a server on each developer's own machine (`vision.md`, `## Operating Context`),
which is the deployment the path form is for.

Source: FR-26, NFR-18; Operator, 2026-12-16

### R17 — `migrate_artifacts` accepts the transient key `resolved_sources_map` in place of `resolved_references_map`

The system accepts a transient descriptor key `resolved_sources_map`, `{original resource text:
declared id}`, in place of `resolved_references_map`. It applies the map in both `dry_run` modes,
before the existence check and the delegation, turning each declared id into the full key
`arkeology://artifact/{WRITE_PREFIX}/{id}.md` with T84 R37's function, and then pops it. The key is
never stored or returned.

The value must be a mapping from strings to strings whose values each pass T87's id rule. A map that
is not a mapping (a list of pairs, a string), or a mapping with a value that is not a valid id (a
full key, `null`, an id with a space), fails only that descriptor's entry with `validation_error`
naming `resolved_sources_map` and saying what is wrong: the shape, or the offending key and value.
The check runs when the map is applied and before the rewrite changes any content, in both `dry_run`
modes, so a bad map neither fails the call nor writes a wrong key into content. In `dry_run=True`
that entry's place in `descriptors` carries the same `error` and `message`, and every other entry is
previewed as usual. In `dry_run=False` it is that entry's `results` item, and the other entries are
written.

**Why (Decision 9 — The map key is renamed):** It now drives `sources:`, and keeping the name
`references` would misdescribe it. A stale caller also sends `references`, which T84 already
rejects. The map is composed by an agent for every document with a resolved source, so one malformed
among hundreds is expected. Left unchecked, a wrong shape raises inside the rewrite and the whole
call answers `internal_error`, the paid dry run included, and a wrong value is formatted into the
stored frontmatter and body, which are written once and never rewritten, while the structured
`sources` field holds something else. The per-entry path exists already, since R27 fails an entry at
this same step.

Source: FR-52, AC-58

### R18 — Inside the `sources:` list, in block or flow style, only matching `resource:` values are rewritten to the full key; every other frontmatter byte stays

Inside the frontmatter's `sources:` list, the system rewrites every `resource:` value whose text,
quotes removed, equals a map key to `arkeology://artifact/{WRITE_PREFIX}/<id>.md`, keeping its
quoting. It handles the shapes T84 R38 handles: block style, whether the key sits on the entry's
`- ` line or on a later line, and flow style on one line (`sources: [{resource: …}]`). It uses T84
R38's mechanics, the same `resource:` scanner and the key from T84 R37's function, so this rewrite
and T84's cannot read one shape two ways. T84's rewrite then runs on the result and leaves these
links alone, because each is already a full key.

This replaces the earlier rule that a flow-style list was not rewritten in content. A `sources:`
shape that neither rewrite can edit (a flow-style list over several lines, an anchor or an alias, a
block scalar) is left as it is by this step, and T84 R38 then fails the entry with
`validation_error` naming `sources`, so a stored field and its content never disagree. The skill
reports that failure with this spec's R38 and its two ways out; the first is to reshape the list in
the document.

Every other frontmatter byte stays unchanged. That includes label `id:`, `title:` and
`last_modified:` lines, the `relationships:` block and a top-level `resource:` key.

Rewriting the rewritten content again with the same map changes nothing.

Source: FR-52, AC-58; T84 R38

### R19 — Body links whose path equals a map key are rewritten to the full key, as today

Markdown body links are rewritten as today (`p12-t56-deterministic-content-reference-rewrite`, R3 to
R5): a link whose path portion equals a map key after normalisation has its target replaced with
`arkeology://artifact/{WRITE_PREFIX}/<id>.md`, with an anchor dropped from the URI and kept as the
note T56 R4 specifies. Link text, fenced code, inline code spans (T84 R38) and bare prose mentions are untouched.

Source: FR-52, AC-58

## 8. Rules — Imported `verified`

### R37 — A descriptor's `verified` list is validated like `revised` and seeds the `verified` annotation at create

When a `migrate_artifacts` descriptor carries `verified`, the system reads it as a list, or as the one
`{by, at}` mapping that OKF v0.2 §5.2 allows in place of a list ("a single verifier MAY be written as
one `{ by, at }` mapping without the list dash", which a consumer MUST treat as a one-element list),
and validates each element, in list order, with T79's provenance-block resolver. `by` and `at` are
both required, and there is no clock fallback. It then writes the list to the artifact's `verified`
annotation (T83 R1), in file order, in the same post-PUT annotation step that seeds
`revision_history`. A single mapping is validated the same way and stored as a one-element list: the
stored shape stays a list, as T83 R1 has it. T83 R10's same-event rule applies within the list: two
elements with the same `by` and the same instant are stored once.

An element the resolver rejects (a bare-role `by`, a missing `at`, an offset-naive `at`, any other
key), a `verified` that is neither a list nor a single mapping, or a list past the annotation size
limit fails only that descriptor's entry in the result, with `validation_error` naming `verified`.
The artifact is not created, and the other entries in the batch are written. An element with no `at`
fails its entry like any other: the server never supplies the time of a verification. Validation
runs before any storage call, at the point where an imported `revised` is validated (R8).

When the annotation step fails and the create records a failure-log entry, that entry carries the
`verified` list being seeded, as it carries the history (T80 R12), and `reconcile_index` restores it
by T83 R5's ordered union.

`verified` has one import-only channel, and the keyword-only `allow_import: bool = False` of the
bulk-create function (the one `migrate_artifacts` calls) is what opens it. With `allow_import` false
a descriptor's `verified` still fails its entry, redirected to `add_artifact_verification` (T83 R19),
and `create_artifact` still writes no `verified` annotation (T83 R2). The flag gates `verified` only:
`revised` is accepted on every create (R8). `migrate_artifacts` passes `True`; the MCP tools never
forward it. The create tools do not accept `verified` for now (Operator, 2026-12-15): this channel
and its flag stay, and the question is revisited when a use for it appears.

**Note:** A `skipped_existing` artifact is never re-imported, so its `verified` list is never
touched, whatever a later descriptor declares. This follows from the `migrate_artifacts` contract
line "No pre-existing artifact … modified", as the note under R8 says of `revised`. That note's
order rule applies to `verified` too: its validation runs before the existence check and in both
`dry_run` modes, so a descriptor with an invalid `verified` fails its entry, naming `verified`,
whether or not the artifact exists, and a dry run reports it. A valid one for an existing artifact is
`skipped_existing`.

Example (Story 4, a producer's verifications arrive with the create):

- Given a file declaring two `verified` entries, `{by: "human:ana", at: 2026-04-02T08:00:00Z}` and
  `{by: "human:ben", at: 2026-04-09T09:30:00Z}`, when it is migrated, then `read_artifact` returns
  both, in that order. Re-running the migration skips the artifact, which exists, and records
  nothing further: `verified` still holds two (FR-70; T83).
- Given a file whose second `verified` entry has `by: "reviewer"` (a bare role), when the batch runs,
  then that file's entry fails with `validation_error` naming `verified` and no artifact is created
  for it. The other files in the batch are written.
- Given a file declaring `verified: {by: "human:ana", at: 2026-04-02T08:00:00Z}` as one mapping, when
  it is migrated, then `read_artifact` returns a list of one entry, `human:ana` at that time. A
  mapping with no `at` fails that file's entry, naming `verified`.

**Why:** T83 R19 left a producer's `verified` list to this task. A post-write pass through
`add_artifact_verification` needed a manifest state, a read per file and a resume case to stay
idempotent. Seeding at create uses the validation and the write that `revised` already uses (R8),
adds no call, and cannot duplicate, because an existing artifact is never re-imported. The seeded
list and the imported `revised` together let T83's `unverified_since_revised` flag read exactly as
it did for the producer's document. `verified` keeps an import-only channel that `revised` no longer
has (R8). The operator decided on 2026-12-15 that the create tools do not accept it yet, for this
reason: a created artifact that claims a `human:` review carries more weight than a revision, since
`revised` only dates the content while a `verified` entry reads as a person's sign-off and drives T83's
`unverified_since_revised` flag. The case for accepting it was that a caller-supplied `by` is the
caller's own assertion in any case (T83 R9's Why), so the restriction controls little, because any
caller can reach `migrate_artifacts`. The single-mapping form is accepted because OKF requires every
consumer to read it as a list of one, and an import that failed on it would fail a file with no
fault.

Source: FR-70; OKF v0.2 §5.2; brainstorming-2026-09-17-okf-v02-adoption D41, D44, D46; adr-2026-09-25-okf-v02-adoption `## Revision — 2026-12-15`; T80 R12; T83 R1, R5, R10, R19; the single-mapping form, the element without `at` and the create tools (Operator, 2026-12-15)

## 9. Rules — Removed name

### R27 — A `migrate_artifacts` descriptor carrying `resolved_references_map` fails that entry, naming `resolved_sources_map`

When a `migrate_artifacts` descriptor carries `resolved_references_map`, the system fails that
entry with `validation_error` naming `resolved_sources_map`, in both `dry_run` modes and in the
place and shape R17 gives its failure.

A descriptor carrying `overwrite` also fails its entry, with `validation_error` naming `create_artifact`,
in both `dry_run` modes. `p15-t78-create-update-split` R25 fails it in the live call only, because the
dry-run response had no per-entry error slot; R17 and R27 give it one, so this task extends R25 to dry
runs.

Example (Story 6, the renamed descriptor key is rejected):

- Given a `migrate_artifacts` descriptor carrying `resolved_references_map`, then that entry fails
  with `validation_error` naming `resolved_sources_map` (plan.md `## Phase 15` removed-name rule;
  brainstorming-2026-09-17-okf-v02-adoption D42).
- Given a stale descriptor carrying `overwrite`, then in `dry_run=True` as in `dry_run=False` that entry
  fails with `validation_error` naming `create_artifact`, and the other entries are handled as usual.

**Why:** AC-80 lists the removed public names and not this transient key. The rule is owed under
plan.md's `## Phase 15 — OKF v0.2 Adoption` rule that each rename task proves the old name is
rejected with a `validation_error` naming its replacement, because `resolved_references_map` is a
row of the migrate contract.

Source: AC-80 (removed-name family); plan.md `## Phase 15 — OKF v0.2 Adoption`, removed-name rule; brainstorming-2026-09-17-okf-v02-adoption D42; `p15-t78-create-update-split` R25

## 10. Rules — Reads take full keys only

Reads take full keys only: `read_artifact` and the `arkeology://artifact/{id*}` resource refuse a
bare id with a `validation_error` naming `artifact_id`. The OKF v0.2 Adoption ADR owns that rule
(`adr-2026-09-25-okf-v02-adoption`, `### 5. Identity`, "Reads take full keys only"), and this task
implements none of it: every link T88 writes is already a full key. R28 to R33, which gave
`read_artifact` a `linked_from` parameter and made the resource and Studio resolve a bare id, are
retired.

## 11. Rules — Skill surface

### R34 — The migration skill uses only Phase 15 names

The migration skill uses only Phase 15 names: `add_artifact_links` (in its commit-refs Step 5),
`create_artifact`, and no `status="active"`. It uses no `references` key or parameter either: the
keys R2 never reads, `references:` among them, are named only where R36 has the skill tell the
operator which files still carry them, and in the snippet's list of them.

Source: brainstorming-2026-09-17-okf-v02-adoption D42, D46, D51

### R35 — The migration skill does not compute generated ids

The migration skill does not compute generated ids. Its offline id snippet and its
"Determining `write_prefix`" step are deleted.

Source: brainstorming-2026-09-17-okf-v02-adoption D42, D46, D51

### R38 — A write entry the server rejects with `validation_error` is not retried in the run, and is reported with its two ways out

When a `migrate_artifacts(dry_run=False)` result entry carries `error: validation_error`, the skill
marks that entry `status: failed` with the server's message in the manifest in Step 3.B, or in the
run's own list in Step 3.A, as Write Performance Z1 R16 maps it, and does not send it again in the
same run. The retry loop of Steps 3.A3 and 3.B5 ("repeat until all entries show `written`") applies
to the other failures only. The other entries of the run are written as usual, and the run goes on to
Step 4, where the entry is listed with its message and its two ways out: the operator corrects the
declared value in the document, or removes the entry from the migration. A later run sends the entry
again, as it sends any `failed` entry (Write Performance Z1 R17), after R3's pass has re-read the
file. Two cases of R45 differ: an entry the server refused for its `path` has other ways out, and an
entry whose result carries `reason: migration_source_root_unset` is not marked `failed` at all,
because the run stops.

Whatever the entry declared, the skill never resubmits it with a changed value. A rejected declared
value is changed only by the operator, in the file: `status: accepted` is not sent as
`status: stable`, and `generated.at: 2026-03-01` is not sent as `2026-03-01T00:00:00Z`.

Example (a rejected value ends in a report):

- Given a file declaring `status: accepted` in a 15-file migration, when the live call returns that
  entry as `validation_error` with T81's message, then the entry is marked `failed`, the other 14
  are written, and the Step 4 report lists the file with the message, "correct `status` in the
  document" and "remove the entry from the migration". The skill makes no second call for it in the
  run. After the operator corrects the file, a new run sends it again and writes it.

**Why:** A `validation_error` for a declared value is deterministic: sending the same entry again
returns the same error, so a loop that repeats until all entries are written never ends for it,
and Step 2a would send a manifest holding the entry back to the write on every later run with no end
state. The shortest way to the goal "all written" is to repair the value, which the server cannot
tell from a declared one, and the stored content would keep the original line, so the structured
field and the frontmatter would disagree for good. Ending the retry for this one error, and naming
the two ways out, leaves the correction with the operator. Throttling and the other failures of
Write Performance Z1 stay retried as that spec says.

Source: FR-23, FR-27; p9-t30-write-artifacts R16, R17, R18

### R45 — The migration skill sends `path` and never `content`, and stops when the server has no root

The skill builds every descriptor of 3.A1, 3.B3 and 3.B5 with `path` (R5) and no `content`. The `path`
is that of a file the operator confirmed in 3.A2, or in the manifest review of 3.B2 and 3.B4, and no
other. The skill reads a file's text only to classify it or to find its title. It never copies that text
into a descriptor, a manifest or a message, and 3.B3 no longer reads the first 150 lines of each file,
because the server reads the file for the description and bounds its own prompt
(`p9-t30-write-artifacts` R10).

When a result entry, from a dry run or a live call, carries `reason: migration_source_root_unset`, the
skill stops the run before any further `migrate_artifacts` call, marks no entry `failed` (the entries
stay `pending`) and tells the operator which setting to add: `MIGRATION_SOURCE_ROOT`, the absolute path
of the project directory, in the server's environment (the `env` block of the `arkeology` entry of the client's file, named
`environment` in opencode and an env table in Codex), and that the server has to be restarted for it to take effect. It never sends
`content` in its place: a server with no root has no path form, and the skill has no fallback (R40).

Any other result entry that carries `error: validation_error`, in a dry run or a live call, is handled
as R38 handles a live one: marked `failed` with the server's message, left out of the later calls of the
run, and listed in Step 4. For an entry the server refused for its `path` (R39 to R42) the two ways
out are to remove the entry from the migration, or to change what the server refused (move or rename
the file, shorten it, or correct its encoding) and run again.

The setting-up skill writes `MIGRATION_SOURCE_ROOT` into the `arkeology` entry of every project-scoped
client file it writes, valued with the absolute path of the project directory, beside the settings it
writes today: `.mcp.json` or `.mcp.jsonc` (`env`), `opencode.json` or `.opencode.json` (`environment`),
`.vscode/mcp.json` (`env`) and `.codex/config.toml` (`[mcp_servers.arkeology.env]`). The global Claude
Desktop entry, which the skill writes only when the operator chose that client, carries no root, because
it has no project directory; an operator on that client adds the setting by hand, and meets the stop
above until then. The operator confirmed on 2026-12-16 that every project-scoped file gets the entry. The
setting belongs in those client entries and never in the `.env` of the Arkeology installation, which
reaches every client launched from it and would hide the stop above from the ones that carry no root (R40;
decided by the operator on 2026-12-22).

Example (Story 7, continued):

- Given a 40-file Step 3.B run against a server whose setting is unset, when 3.B3 sends its first batch,
  then every entry of the answer carries `reason: migration_source_root_unset`, the skill makes no
  second call, all entries are still `pending`, and the operator is told to add
  `MIGRATION_SOURCE_ROOT`. Nothing is sent as `content`.
- Given the setting set and a file `docs/notes.txt` in a 40-file migration, when 3.B3 runs, then that
  entry is marked `failed` with the server's message, is left out of 3.B5, and the Step 4 report lists
  it with the message and its two ways out. The other 39 are written.

**Why:** The skill learns that the root is missing from the server's answer,
because it cannot see the server's environment. Stopping is cheap, since nothing is written when every
entry of the first call fails alike, and the entries stay `pending` for the run after the operator adds
the setting. A fallback to `content` would send every document back through the model, which is the
cost and the unchecked copy this change removes, and it would hide the missing setting; the repository
takes no fallback path to work around a missing requirement (AGENTS.md, Non-Negotiable Rules).

Source: FR-23, FR-26, NFR-18; Operator, 2026-12-16

## 12. Boundaries

**Always:**
- Run the pre-write checks over the whole migration before the first `migrate_artifacts` call, and
  show the operator what R36 lists before that call.
- Read frontmatter, check it and resolve sources only in the one SKILL.md snippet, and copy what it
  prints into the descriptor. The skill composes none of those fields.
- Branch on a `migrate_artifacts` result's `reason`, never on its `message`.
- Pass declared values verbatim, and let the server reject what it rejects. Never repair a value.
  An entry rejected with `validation_error` is reported with its two ways out and not sent again in
  the run (R38).
- Leave content rewriting to `migrate_artifacts`. The agent never edits content.
- Send a declared id and let the server expand it to a full key (T84 R37). The skill never builds a
  full key and never reads the write prefix.
- Keep the `public` / `_inner` pattern with `try/except Exception`, and log to stderr only.
- Send `path` and never `content` from the skill, and send only the path of a file the operator
  confirmed (R45). The server reads a `path` only after R41's checks, in R41's order, and answers every
  refusal that depends on the file system with the one message.

**Ask First:**
- Resolving a target without `id:` by its generated id.
- Accepting `verified` on `create_artifact` or `create_artifacts`. It is decided against for now
  (R37), and `revised` is accepted there (R8).
- Giving `path` to `create_artifact`, `create_artifacts`, `update_artifact` or `update_artifacts`
  (R39), reading an extension other than `.md`, `.markdown` and `.mdx` (backlog item B-23), or
  changing the size bound of R42.

**Never:**
- Change `read_artifact`, the `arkeology://artifact/{id*}` resource or Studio. Reads take full keys
  only, and the OKF v0.2 Adoption ADR owns that (section 10).
- Read an excluded path, or use `sources[].id` to resolve or rewrite anything.
- Resolve, normalise or rewrite `relationships`, or add a `namespace` to one. The skill only lists
  the targets no file declares (R36) and never changes the entry.
- Truncate, shorten or rewrite a declared `description`, or call a text model for an entry that
  declares one (R5).
- Map a lifecycle `status`, or read `references:`, `timestamp:` or `authored:`.
- Drop, filter or repair a `verified` element in the skill before the call (R7, R37).
- Record a producer's verification in a second call after the write. R37 seeds it at create.
- Send a file's text as `content` from the skill when `MIGRATION_SOURCE_ROOT` is unset, or in any other
  case (R45). Revisit if the operator rules that a server without files needs the skill.
- Let the root, an extension list or a size bound come from a tool parameter or a descriptor (R40).
  Revisit only with an operator ruling on who may widen what the server reads.
- Return or log a file's text anywhere but the dry-run field (R44).
- Add a content hash or any drift detection between the dry run and the write (R43). Revisit if a file
  edited between the two is found stored with a description that no longer fits.
- Ship a script with the skill (FR-23), or keep a copy of the snippet's reader, checks or resolver
  in `references.py`.
- Change `_scope.py`, `annotations.py` or `_reference_filter.py`. Migrate stored artifacts (T90).
  Rewrite the schema resource (T89). Edit README, SERVER-REFERENCE, CHANGELOG or AGENTS.md (T91), or the
  setting-up skill's agents snippet (T95), except the README row of the deleted `backfilling-references`
  skill (baseline). T91 owns the AGENTS.md row for `references.py`, which still describes the module
  as migration reference-resolution helpers; this task leaves it. The setting-up skill's SKILL.md is
  touched only for the entries of R45 in the client files it writes, and T91 documents `MIGRATION_SOURCE_ROOT` in README
  and SERVER-REFERENCE (Hand-offs).

## 13. For the developer agent

### Baseline — the migration-skill group of backlog item B-20, and four of its server and skill items, are T88's first implementation step

The shipped skill still does what Write Performance Z1 — write_artifacts + migrate_artifacts + P4
Section Truncation (`p9-t30-write-artifacts`) revised on 2026-11-15, and backlog item B-20 holds the
code for it. T88 states that baseline and does it **first**, before any step of Testing Approach.
It is three things:

- the status mapping of that spec's R16 to R19 and R21: each `results` entry becomes a manifest
  `status` and, when written or already indexed, its `artifact_id`; only `pending` and `failed`
  entries are sent; failed entries are listed; the manifest schema carries `status`, `error` and
  `artifact_id`; and one `reconcile_index` call and one re-send repair `unindexed` results (that
  spec's R20 is the existing-key rule of the bulk write and is not part of this);
- the deletion of `scripts/validate_manifest.py`, which the same spec removes because the skill
  bundles no manifest validator (its R19);
- the deletion of the `backfilling-references` skill, with its README row, and of its entry in the
  drift test's skill list.

The skill branches on a result's `reason`, never on its `message`: that spec's R16 tells the kinds
of result apart by each entry's own keys and nothing else.

**Why first:** if the validator survives, it still requires a `date` field on every pending entry,
so after T88 renames the field to `generated_at` the manifest check of Step 3.B rejects every
manifest of more than ten files. The drift test still runs the `backfilling-references` snippets
against `extract_references_list`, which T88 deletes. If the group lands after T88 instead, T88's
SKILL.md and `schema.yaml` edits describe a skill that no longer looks like the one in the text.

**Four more items of B-20 move into T88**, so that the server and the skill change together. Each is
done in the baseline, before step 1, with its own test, and is stated by the rule it implements and not
by B-20's wording:

- **(a) The dry run returns `{index, description}` only.** `migrate_artifacts(dry_run=True)` returns for
  each descriptor its `index` and its clipped `description` and no other field the caller submitted,
  except the rewritten `content` of a descriptor carrying a non-empty reference map
  (`p9-t30-write-artifacts` R6). File: `src/arkeology/tools/migrate_artifacts.py`. Test, in
  `tests/unit/test_tools_migrate_artifacts.py`: five descriptors, three with a description, give five
  entries holding `index` and `description` and no `content`, and no write call is made; a descriptor
  with a non-empty map also returns its rewritten `content` and no map. The map is
  `resolved_references_map` until R17 renames it in step 5.
- **(b) An empty or whitespace-only model answer is a generation failure** (`p9-t30-write-artifacts`
  R9). File: `src/arkeology/tools/migrate_artifacts.py`. Test, in the same test file: a descriptor with
  no description whose model answer is empty, and one whose answer is three spaces, each have no
  `description` in the dry-run entry and are listed in `generation_failed`, and a live call skips each
  with `reason: description_generation_failed` and writes nothing for it.
- **(c) The skill passes a computed `artifact_concurrency` without asking**
  (`p10-t39-caller-controlled-artifact-concurrency` R6, with the step text of its R8). In 3.A3, 3.B3
  and 3.B5 the skill uses `min(file_count, 15)`, or the operator's own value when the operator gave
  one, names it in its progress line, and asks nothing. File: the migrating skill's `SKILL.md`. Test:
  the text check of step 3 below, and a manual check.
- **(d) The skill sends batches of 15** (`p10-t39-caller-controlled-artifact-concurrency` R7). In 3.B3
  and 3.B5 the skill splits the pending descriptors into batches of 15 whatever `artifact_concurrency`
  is, and reports progress after each batch. File: the migrating skill's `SKILL.md`. Test: the same text
  check, and a manual check.

The rest of B-20 is not part of this baseline and does not move.

### Files to Touch

T88 lands after T77, T80, T81, T83, T84, T87 and T95. The first six bring T76, T78 and T79 with them,
and T95 owns the agents snippet and the setup text it names, which this task leaves alone. T88 edits the
code that T76–T87 leave. It calls T84 R37's expansion function in `artifact.py`, and shares the
`resource:` scanner of T84 R38's `expand_bare_artifact_links` in `references.py`; T84 adds both. It
builds on the manifest status rules of Write Performance Z1 (`p9-t30-write-artifacts`, R16 to R19),
which the baseline above puts in place first. The rows below describe the skill and the code as they
stand after the baseline.

| File | Action | Notes |
|------|--------|-------|
| `tests/unit/test_references_resolution.py` | Rewrite | Snippet tests. They extract the fenced snippet from SKILL.md, never retyped, and run it as a subprocess over temporary files built from one case table: reader, pre-write checks (including `unread_keys`, `invalid_timestamp`, `written_file_missing`, `relationship_target_unknown` and the `case_only_confirmed` record), the printed `title`, `description` (with its over-bound flag), `tags` and `file_extension`, path-to-declared-id map, source resolution with fill. They import nothing from `references.py` |
| `src/arkeology/references.py` | Modify | Keep only what the server calls: `rewrite_content_sources` and `expand_bare_artifact_links` (T84), with `normalize_reference_path`, which the content rewrite applies to body-link targets and to the map's keys, and the private helpers they use. Delete `extract_references_list`, its manual fallback and regexes, `ManifestEntry`, `build_path_to_id_map` (with `DuplicateManifestPathError`), `join_reference_path` and `resolve_reference`: no server code calls them and the snippet is the one implementation of reading, checking and resolving (R1). Rename `rewrite_content_references` to `rewrite_content_sources`, retargeted to `resource:` lines in `sources:`, block and flow style, taking the write prefix and building each key with T84 R37's function; it shares the `resource:` scanner and the inline-code-span detection with `expand_bare_artifact_links` and does not copy them. Update the module docstring, which no longer describes the skill's algorithm. T91 owns the AGENTS.md row for this module; do not edit it here |
| `src/arkeology/errors.py` | Modify | Delete `DuplicateManifestPathError`. Only `build_path_to_id_map` raised it, and nothing else in `src/` or `tests/` names it |
| `tests/unit/test_assertion_dict_key_guard.py` | Modify | Update the one comment that names `build_path_to_id_map`, which step 1 deletes, so that it describes the snippet's case table instead. The allow-listed strings stay: an entry no test uses fails nothing |
| `tests/unit/test_references_content_rewrite.py` | Modify | Retarget to `sources:` and to full-key output |
| `tests/unit/test_skill_artifact_id_drift.py` | Modify | Keep the file name, because `pyproject.toml`'s `also_copy` comment names it. The `backfilling-references` entry is already gone (baseline). The id snippet and `references:` cases go, since the skill no longer computes ids. What stays: the one case-table test that compares the snippet's id, timestamp and description-bound verdicts with T87's validator, T79's parser and `DESCRIPTION_MAX_LENGTH` in `artifact.py`, and the text checks of R34, R35, R7 and R38, with those of R45 and of Baseline (c) and (d) (step 3 below) |
| `plugins/arkeology/skills/migrating-to-arkeology/SKILL.md` | Modify | The one snippet: it reads the frontmatter, runs the pre-write checks (R3, R4, R36), resolves sources (R12 to R15) and prints the finished fields (R1), with the failure stop. Around it: the pre-write check step, with the confirmation of R4 and R36 and the record of the rung that gave each `generated_at` (R6); the descriptor table (R5), whose frontmatter-derived values are copied from the snippet's output and `verified` is passed verbatim (R7); the unresolved sources, the unknown relationship targets and the `written_file_missing` entries reported once in the Step 4 report (R13), beside the failed entries with their two ways out (R38); the `generated_at` chain; the `case_only_confirmed` record on the manifest (R4); the `description` handling of R5: "truncate or rewrite to fit" goes from 3.A1 and 3.B1, 3.B3 sends an entry whose declared description is over the bound through the dry run and keeps the declared text in the manifest, and 3.A makes one `dry_run=True` call for such entries before 3.A2, so its note that the only call is `dry_run=False` changes; the retry loops of 3.A3 and 3.B5 stop for a `validation_error` entry (R38); delete the id snippet, `write_prefix` step and `references:` sections; Step 5 → `add_artifact_links`, with one sentence saying that the migration's writes are not on the session's commit list (`p15-t95-snippet-slimming` R4). No verification step is added, and Step 2a's all-`written` branch still goes straight to Step 4. The skill gains no `scripts/` file. R45: every descriptor of 3.A1, 3.B3 and 3.B5 carries `path` and no `content` (the `content` row of the 3.A1 and 3.B3 tables becomes a `path` row, and the 3.A2 checkpoint no longer asks for a non-empty `content`); 3.B3 stops reading the first 150 lines; the stop and the message when a result carries `reason: migration_source_root_unset`; the failed-entry handling of a dry-run `validation_error` and the ways out of a refused `path`. Baseline (c) and (d): the 3.A3, 3.B3 and 3.B5 text of `p10-t39-caller-controlled-artifact-concurrency` R8 |
| `plugins/arkeology/skills/migrating-to-arkeology/schema.yaml` | Modify | `date` → `generated_at`; tier-3 comment no longer says "overwrites in place" (T78). The optional per-entry field `case_only_confirmed` (R4), and the `description` comment: a declared description over the bound stays whole in the manifest and the dry run shows its clip (R5). `artifact_id`, which R13's report reads, is already there from the baseline |
| `tests/unit/test_tools_migrate_artifacts.py` | Modify | Baseline (a) and (b): the dry-run shape and the empty-answer cases. Replace the T56 `resolved_references_map` tests; add the malformed-map cases of R17 and R27 in both `dry_run` modes |
| `tests/unit/test_tools_migrate_artifacts_path.py` | Create | The path form (R39 to R44), over temporary directories built with `tmp_path`, with one case table for R41's refusals. No AWS and no file outside `tmp_path` |
| `src/arkeology/tools/migrate_artifacts.py` | Modify | `resolved_sources_map` step (each declared id expanded to the full key by T84 R37's function), after checking per entry that the map is a mapping of strings to strings whose values pass T87's id rule (R17); old-key rejection (R27), both reported per entry in both `dry_run` modes; validate and forward `revised` and `verified`. Baseline (a) and (b): the dry-run response shape, and an empty or whitespace-only model answer as a generation failure. The path step (R39 to R44), first in the function and before description generation: the exactly-one check, the root check, R41's rules in R41's order, the read bounded by the new constant `MIGRATION_FILE_MAX_BYTES` (1,000,000 bytes), the UTF-8 decode; it sets the descriptor's `content`, removes `path`, and sends a failed entry down the per-entry failure path R17 uses, out of description generation and out of the text-model check |
| `tests/unit/test_tools_write_artifacts.py`, `test_tools_write.py` | Modify | `verified` redirect unless `allow_import`; a create that carries `revised`, through `create_artifact` and `create_artifacts`; import create with `verified` |
| `src/arkeology/tools/write_artifacts.py` | Modify | A descriptor's `verified` fails the entry, redirected to `add_artifact_verification` (T83 R19), unless the bulk-create function (the one `migrate_artifacts` calls) is called with the keyword-only `allow_import: bool = False` set to `True`. `migrate_artifacts` passes `True`; the server's `create_artifacts` wrapper never forwards it, so the MCP tool cannot set it. The flag gates `verified` only: a descriptor's `revised` is validated and forwarded on every call (R8) |
| `src/arkeology/tools/write.py` | Modify | The create inner function takes an optional `revised`, which `create_artifact` also exposes, and an internal `verified` that only the `allow_import` path supplies. It validates `revised` with T79's resolver, writes it to object metadata and to every vector by the projection an update uses, and seeds history `[generated, revised]`. It writes the `verified` list to its annotation in the same post-PUT annotation step. A failure-log entry it writes carries that list, as it carries the history |
| `tests/unit/test_data_resources.py` | Modify | In step 1's commit, delete `test_build_path_to_id_map_matches_live_write_artifact_full_key` and the module-level `ManifestEntry` and `build_path_to_id_map` import, which step 1 breaks; the AC-58 end-to-end case in step 5 is the successor of that test. Nothing else changes: the artifact resource is untouched |
| `tests/unit/test_server.py`, `src/arkeology/server.py` | Modify | `create_artifact` takes an optional `revised` block, and the redirect row for `revised` in T78's table goes. The `create_artifact`, `create_artifacts` and `migrate_artifacts` docstrings name `revised`; the `migrate_artifacts` docstring also names `resolved_sources_map` and `verified`, and says that a descriptor carries exactly one of `path` and `content`. The tool forwards `path` and `content` unchanged and adds no parameter for the root |
| `tests/unit/test_config.py` | Modify | `MIGRATION_SOURCE_ROOT` (R40): unset is accepted and reads as absent; an existing absolute directory is accepted and held with its symlinks resolved; a relative path, a missing path, a file, an empty value and a whitespace-only value each fail through `load_settings` with a message naming the setting |
| `src/arkeology/config.py` | Modify | The optional `MIGRATION_SOURCE_ROOT` field, its validator (R40) and the snake_case property the other settings have. Settings load before the startup checks, so `startup.py` and its eight checks do not change |
| `plugins/arkeology/skills/setting-up-arkeology/SKILL.md` | Modify | R45: the example of each project-scoped client file (`.mcp.json`, `opencode.json`, `.vscode/mcp.json`, `.codex/config.toml`) and its settings table gain `MIGRATION_SOURCE_ROOT` under that file's own key (`env`, `environment`, `env` and `[mcp_servers.arkeology.env]`), which the skill sets to the absolute path of the project directory and never asks the operator for. The setting goes into those four examples and their table only, never into the shared instruction line of Step 4, which the Claude Desktop entry follows too. Only this: the agents snippet and the setup text it names are T95's, and the rest of the skill and its `references/` are T91's |

### Contracts

Make these on top of the T78–T87 amendments, and before writing the tests:

Each bullet is a replacement of what the contract says today, as revised on 2026-11-15, not an
addition beside it.

- **`modules/arkeology.tools.migrate_artifacts.md`**, `### migrate_artifacts`. The contract already
  holds a `resolved_references_map` row, whose value is a full artifact key and whose rewrite the T56
  spec owns. There is one map row after this change:
  - Preconditions: rename that row to `resolved_sources_map`. Its value is
    `{original resource text: declared bare id}`; the server expands each id to the full key
    `arkeology://artifact/{WRITE_PREFIX}/{id}.md` with T84 R37's function, and its rewrite rule is R18
    and R19 of this spec in place of the T56 spec. The clauses "in both `dry_run` modes", "before the
    existence check and the write" and "no response ever surfaces it" stay.
  - Postconditions: the dry-run entry that also returns its rewritten `content` is the one whose
    descriptor carried a non-empty `resolved_sources_map`.
  - Preconditions: `resolved_sources_map` must be a mapping of strings to strings whose values pass
    T87's id rule; otherwise that descriptor's entry fails with `validation_error` naming
    `resolved_sources_map` and saying what is wrong (R17).
  - Postconditions: in `dry_run=True`, an entry that fails validation under R17, R27 or `p15-t78-create-update-split` R25 appears at its
    `index` in `descriptors` carrying `error` and `message` in place of a description preview, and the
    call does not fail; in `dry_run=False` it is that entry's `results` item. No other entry is
    affected.
  - Preconditions: "an unknown key has no effect" gains one exception. `resolved_references_map` fails
    its entry with `validation_error` naming `resolved_sources_map`, in both `dry_run` modes (R27).
  - Preconditions: the `overwrite` row that `p15-t78-create-update-split` R25 removes fails its entry in
    both `dry_run` modes here, with `validation_error` naming `create_artifact`, because this task adds the
    per-entry failure slot to the dry run (R27).
  - Add a `revised` row: `by` and `at` required, validated by T79's resolver with no clock fallback;
    written to object metadata and to every vector; seeds `[generated, revised]`; an invalid block
    fails only its descriptor's entry, naming `revised` (R8). It is the same row `create_artifact`
    and `create_artifacts` carry.
  - Add a `verified` row: import only; a list of `{by, at}` with both required, or the one `{by, at}`
    mapping, which is stored as a list of one; each element validated by T79's resolver with no clock
    fallback; seeds the `verified` annotation at create, in file order, with the same event stored
    once; an invalid element, including one with no `at`, fails only its descriptor's entry with
    `validation_error` naming `verified`; the `verified` list of an existing artifact that is skipped
    is never touched (R37).
  - "No pre-existing artifact … modified" stays unchanged.
  - Preconditions: the key table's `content` row leaves the required rows and is replaced by a
    `path` row and a `content` row, of which exactly one is required (R39). `path`: a
    path relative to the directory `MIGRATION_SOURCE_ROOT` names, with POSIX separators, joined to that
    root by the server and read under R41 and R42. `content`:
    as before. A descriptor carrying both or neither fails its entry with `validation_error` naming
    both keys.
  - Preconditions: a descriptor carrying `path` needs `MIGRATION_SOURCE_ROOT` to be set on the
    server. Unset, the entry fails with `validation_error` naming the setting and carries
    `reason: "migration_source_root_unset"` (R40). The contract states the setting in one line and
    names this rule as its authority. The setting is validated when the settings load and is never a
    parameter.
  - Errors: the per-descriptor `validation_error` list gains each refusal of R41 (the three that
    depend on the text of `path`, each with its own message, and the one message shared by the rest),
    the size and encoding refusals of R42, and R39's.
  - Invariants: the server reads a file only from inside the root, only a regular file whose extension
    is `.md`, `.markdown` or `.mdx` in any letter case, and never one with a component, counted from the
    root, that begins with a dot, either in `path` as spelled or after links are resolved. It returns and logs a file's text nowhere but in the dry-run
    `content` field. `path` is never echoed, stored, forwarded to `write_artifacts` or returned
    (R41 to R44). There is no content hash and no drift detection (R43).
  - Postconditions: the entry of a descriptor that fails R39 to R42 is placed as the same Postcondition
    places a failure under R17 or R27: at its `index` in `descriptors` in `dry_run=True`, as its
    `results` item in `dry_run=False`, carrying `error` and `message`, and `reason` in the unset case.
    No other entry is affected.
  - No change to the other four tools' contracts: `create_artifact`, `create_artifacts`,
    `update_artifact` and `update_artifacts` gain no `path` (R39).
- **`modules/arkeology.tools.write.md`**, `### create_artifact`: an optional `revised` block, `by`
  and `at` required, validated by T79's resolver with no clock fallback, written to object metadata
  and to every vector and seeding `[generated, revised]`; an invalid block is `validation_error`
  naming `revised`. T80's line "`create_artifact` writes `[generated]`" is true only of a create that
  carries no `revised`; say so beside it. The create path `migrate_artifacts` uses, with an import
  `verified`, also writes the `verified` annotation (T83's "`create_artifact` writes no `verified`
  annotation" stays true of the tool, which never receives `verified`).
- **`modules/arkeology.tools.write_artifacts.md`**, `### create_artifacts`: a descriptor may carry
  `revised` (R8). A descriptor's `verified` fails its entry unless the bulk-create function is called
  with the keyword-only `allow_import=True`, which only `migrate_artifacts` passes. The MCP tool
  never forwards it. The flag gates `verified` only.
- **`data/s3.artifact.md`**, `## Compatibility Guarantees`: `revised` is absent at create unless the
  create carries one, and afterwards moves only on an update.
- **`data/s3vectors.artifact.md`**: the same exception for `revised_by` and `revised_at` on every
  vector, which T79's "the same rows" otherwise leaves as "absent until the first update".
- **`data/s3-annotations.artifact.md`**: create seeds `revision_history` with `[generated]`, or with
  `[generated, revised]` for a create that carries `revised`. Create writes no `verified` annotation,
  except for an import that carries `verified`, which seeds it with the validated list in file order,
  the same event stored once.
- No `read_artifact`, resource, Studio or design contract changes in this task: reads take full keys
  only, and the OKF v0.2 Adoption ADR owns that (section 10).
- `references.py` has no contract and gets none, and neither does the skill's snippet. The
  snippet's case table is its authority for reading, checking and resolving, and `references.py`'s
  docstrings and unit tests stay the authority for the content rewrite the server calls.

### Testing Approach

**Before step 1** is the baseline (section 13, Baseline): B-20's migration-skill group and the four
items (a) to (d) that move with it, done and green first, with their own test changes. Steps 1 to 9
run on the skill and the tool it leaves.

**TDD order** (each test file confirmed red before the implementation file it gates):

1. `tests/unit/test_references_resolution.py` → the snippet in the migration skill's SKILL.md. The
   file extracts the snippet from SKILL.md and runs it as a subprocess, with the test interpreter
   (PyYAML is a project dependency), over temporary files built from one case table; the snippet is
   the code under test and the code the migration runs. The same commit removes the `references.py`
   helpers that Files to Touch deletes.
   - Reader:
     - `id: 001`, `id: 1.0` and timestamps come back as literal strings;
     - no block, or an unclosed `---`, means nothing declared;
     - invalid YAML or a non-mapping block is unreadable;
     - a block carrying only `references:`, `timestamp:` and `authored:` yields no `generated`, no
       `sources` and no date (R2).
   - **AC-81**: two files declaring `plan` produce one `duplicate_id` naming both paths.
   - An invalid id is an `invalid_id`, reported with T87's message. A missing file of a `pending` or
     `failed` manifest entry is `missing_file`, an unparseable block `unreadable_frontmatter`, and two
     manifest entries that normalise to the same path `duplicate_path`. `Spec-A` and `spec-a` are a
     `case_only_ids` group, which asks and does not stop. Each outcome carries its `kind` (R3, R4).
   - A missing file of a `written` manifest entry is `written_file_missing`, which does not stop, and
     a source that names it stays unchanged and carries that kind (R3, R13). The same file missing on
     a `pending` entry is `missing_file`.
   - Confirmation record (R4): a manifest in which every entry of the `Spec-A`/`spec-a` group carries
     `case_only_confirmed` equal to its own declared id gives no `case_only_ids` outcome. An entry
     without the field, or holding a different id (the id was edited), or a third id that differs only
     in case, gives the outcome again.
   - Timestamps (R3): a file that a resolved source names and that declares `revised.at: 2026-04-02`
     (a bare date) or an offset-naive `generated.at` is an `invalid_timestamp` naming it. The same
     value on a file no source names stops nothing. Step 3 holds the snippet's verdict to T79's
     parser.
   - Unread keys (R36): a block carrying `references:`, `timestamp:` or `authored:` gives one
     `unread_keys` outcome naming the key, which asks and does not stop; a block carrying none gives
     none.
   - Relationship targets (R36): a `to` with no `namespace` that no file in the manifest declares
     gives one `relationship_target_unknown` outcome naming the citing file and the id, which asks
     and does not stop, and the printed `relationships` equal the frontmatter list. A `to` that a file
     declares, whatever that entry's `status`, gives none. A `to` that carries a `namespace` gives none,
     whatever id it names. Ids compare exactly, so a `to` that differs from a declared id only in case
     is unknown.
   - Descriptor fields (R5): the printed `title`, `description` and `tags` equal the frontmatter
     values, verbatim. A declared description of 280 characters is within the bound and one of 281 is
     over it, and the printed flag says which. A file declaring `id: design` under `design.markdown`,
     `guide.mdx` or `NOTES.MD` prints `file_extension: .md`; a file with no `id` keeps its own
     extension.
   - Inputs (R1): the snippet reads the files its input names and nothing else, and no Git history.
     An entry's `generated_at`, `status` and `artifact_id` come from the input and nowhere else.
     Case-only confirmations are read from the input's `case_only_confirmed`, and an input without
     the field lists the group. A source whose target declares neither `revised` nor `generated.at`
     gets the target entry's input `generated_at` as its `last_modified`, whatever the target's
     `status` and wherever it sits in the input; a target that declares `revised.at` gives that
     instead, and one that declares `generated.at` gives the same text its input `generated_at`
     holds (R6, first rung). Shuffling the input leaves every printed value unchanged.
   - Report lists (R13): a resolved source whose target entry has `status` `failed` or `pending`
     gives one `target_not_written` line naming the citing file, the target's path and declared id,
     and the citing entry's `artifact_id` when the input has one; a target with `status` `written`
     gives none; a target removed from the input gives `not_in_manifest`, not `target_not_written`.
     A Step 3.A input (`pending` entries before the writes, the run's own `written` and `failed`
     outcomes for the Step 4 report, no manifest fields) produces the same lists as the equivalent
     manifest.
   - A `verified` declared as one `{by, at}` mapping is printed as declared, and so is a list (R5, R7).
   - **AC-58**, resolution:
     - a renamed target, a target later in the manifest and a `../` path all resolve to the
       declared id, the entry carrying `resource: arkeology://artifact/<id>` and the map holding
       `{original text: declared id}`;
     - a target stored under another markdown extension (`design.markdown` declaring `id: design`)
       resolves to `arkeology://artifact/design`, and its own descriptor prints `file_extension: .md`,
       so the key T84 R37's function builds from that id is the key the target is written under
       (R5);
     - a URL, an excluded or never-migrated path, an id-less target and an `arkeology://` entry
       stay unchanged, an excluded or never-migrated path as `not_in_manifest` and an id-less target
       as `target_has_no_id` (R13);
     - an excluded path is never opened (R14): the case puts a directory at that path, which would
       fail if opened as a file, and the snippet's output carries no error for it;
     - a label equal to another file's id resolves nothing;
     - an absent `last_modified` gets the target's `revised.at`, or its `generated.at`;
     - a present one, other keys and the entry order are kept;
     - shuffling the input gives the same output (the note under R12).
2. `tests/unit/test_references_content_rewrite.py` → `rewrite_content_sources`.
   - A `resource:` on the `- ` line, on a continuation line and in a flow-style
     `sources: [{resource: …}]` on one line are all rewritten to
     `arkeology://artifact/<prefix>/<id>.md`, with quotes kept.
   - Label, title and `last_modified` lines stay byte-identical. So does a `relationships:` block
     whose `to:` equals a map key, and a top-level `resource:`.
   - URLs, fenced code and inline code spans are untouched. A body link is rewritten to the full key,
     with its anchor note.
   - The key equals what T84 R37's function gives for the same id and prefix.
   - A second run changes nothing, and T84's `expand_bare_artifact_links` run over the output changes
     nothing.
   - A `sources:` list in a shape T84 R38 refuses (a flow-style list over several lines, an anchor,
     an alias, a block scalar) comes back byte for byte, with no partial edit, so that T84's check is
     what fails the entry.
3. `tests/unit/test_skill_artifact_id_drift.py` → the migration skill's SKILL.md.
   - Delete the id and `references:` cases and `test_punctuation_collapse_cases_share_a_slug`, since
     the skill no longer computes ids.
   - The one case-table comparison with the server (R3). Each case is a value written into a
     temporary file's frontmatter, run through the snippet, and given to the server's own rule.
     The values are declared ids (valid, `001`, `1.0`, upper case, empty, over 128 characters, a
     leading or trailing non-alphanumeric, `a/b`, `a..b`), compared with T87's validator in
     `artifact.py`, and `generated.at` and `revised.at` (offset-aware, `Z`, offset-naive, a bare
     date, a fraction), compared with T79's timestamp parser, and declared descriptions of 280 and
     281 characters, compared with `DESCRIPTION_MAX_LENGTH`. Assert that the snippet's verdict
     equals the server's for every case, and, for a rejected id, that the snippet's message equals
     T87's. The snippet restates three server rules, and this is the one test that holds them to the
     server's; nothing else compares the snippet with server code.
   - Text and layout checks on the migration skill (R34, R35, R7, R1, R5, R38, R45, and Baseline (c)
     and (d)): SKILL.md contains
     none of `link_metadata`, `write_artifact`, `status="active"` or `add_artifact_verification` as
     whole words. It names `references:`, `timestamp:` and `authored:` only in the two places R36
     gives them: the sentence of the pre-write step that tells the operator which keys the import
     never reads, and the snippet's list of those keys. The test finds every occurrence of each of
     the three names and requires it to lie in the fenced snippet or under the pre-write step's
     heading, so none is in the descriptor table, in a frontmatter example or in a step that reads
     or resolves a link. SKILL.md has no id snippet and no `write_prefix` step, and its descriptor
     table has a `verified` row that passes the declared value verbatim. It no longer says
     "truncate or rewrite to fit", and the retry text of 3.A3 and 3.B5 names `validation_error` as
     the failure that is not retried. The skill's directory holds no `scripts/` folder (FR-23; the
     baseline deleted the last script).
   - Further text checks. Baseline (c) and (d): 3.A3, 3.B3 and 3.B5 each name
     `artifact_concurrency = min(file_count, 15)`, SKILL.md holds no instruction to ask the operator to
     confirm or supply a concurrency value, and 3.B3 and 3.B5 each name batches of 15. R45: the
     descriptor tables of 3.A1 and 3.B3 hold a `path` row and no `content` row, no step reads the first
     150 lines of a file, and SKILL.md names `MIGRATION_SOURCE_ROOT` and `migration_source_root_unset`, and its Step 5 says that
     the migration's writes are not on the session's commit list (`p15-t95-snippet-slimming` R4).
     The setting-up skill's example for each of the four project-scoped client files holds
     `MIGRATION_SOURCE_ROOT` in its environment block, under that file's own key (`env`, `environment`,
     `env`, `[mcp_servers.arkeology.env]`), and the shared instruction line of its Step 4 names no
     `MIGRATION_SOURCE_ROOT`.
4. `tests/unit/test_tools_write_artifacts.py`, `test_tools_write.py` → `write_artifacts.py`,
   `write.py`.
   - A `create_artifacts` descriptor carrying `verified` fails naming `add_artifact_verification`
     (T83 R19), unless the bulk-create function is called with `allow_import=True`. The server's
     wrapper never forwards that keyword. The flag does not touch `revised`: a descriptor carrying a
     valid one is accepted with the flag at its default.
   - **AC-90**: `create_artifact` and a `create_artifacts` descriptor carrying a valid `revised` (R8):
     the artifact stores `revised` canonically in object metadata and on every vector, and its
     history, read back, is `[generated, revised]`; a later `update_artifact` moves `revised` to the
     updater and makes the history three entries.
   - An invalid `revised` (a missing `at`, a bare-role `by`, an offset-naive `at`, an extra key)
     fails the `create_artifact` call, and only that `create_artifacts` entry, with
     `validation_error` naming `revised`. No artifact is created for it, and the other entries in
     the batch are written.
   - The same invalid `revised` or `verified` in a `migrate_artifacts` descriptor fails that entry
     in a dry run too, and fails it when the artifact already exists (no `skipped_existing`), with
     the existence check not called and the stored artifact unchanged.
   - Import create, with `allow_import=True`: the artifact's `verified` annotation holds the list in
     file order, a repeated event once. A `verified` given as one `{by, at}` mapping is stored as a
     list of one; a mapping or an element with no `at`, and a `verified` that is a string, fail the
     entry naming `verified`.
   - When the annotation step fails after the PUT, the failure-log entry carries the `verified` list
     (a list of one for a single mapping) and the history.
   - A create that carries no `revised` still writes no `revised_*` key and `[generated]` as its
     history (T79's and T80's tests stay), and no `verified` annotation (T83's test stays).
5. `tests/unit/test_tools_migrate_artifacts.py` → `migrate_artifacts.py`.
   - `resolved_sources_map` rewrites content to the full key in both `dry_run` modes and never leaks
     into results.
   - Removed-name rule (R27): `resolved_references_map` fails only its entry, naming
     `resolved_sources_map`, in both `dry_run` modes.
   - `overwrite` (`p15-t78-create-update-split` R25, extended to dry runs by R27): a descriptor carrying
     it, whatever its value, fails only its entry with `validation_error` naming `create_artifact`, in
     both `dry_run` modes, at its `index` in `descriptors` in `dry_run=True`, and writes nothing in
     `dry_run=False`.
   - A malformed `resolved_sources_map` (R17): a list of pairs, a string, and a mapping whose value is
     a full key, `null` or an id with a space each fail only their own descriptor's entry with
     `validation_error` naming `resolved_sources_map` and saying what is wrong, in both `dry_run`
     modes. The call does not return `internal_error`. In `dry_run=True` the other entries are
     previewed, with their rewritten content, and the failed entry carries `error` and `message` at
     its `index`. In `dry_run=False` the other entries are written, and no content built from the bad
     map reaches storage.
   - **AC-58 end to end**: descriptors whose `sources`, `relationships` and `resolved_sources_map` are
     the snippet's own printed output over the Story 2 fixture files, run with `dry_run=False`, so the
     test rests on the code the migration runs. `read_artifact` on A shows the resolved source as the full key, with its label,
     title and filled baseline, plus rewritten content holding the same full key, untouched URL and
     excluded entries, and `relationships` equal to the input with no `namespace`. A second target
     whose file is `design.markdown` declaring `id: design` is stored at `{WRITE_PREFIX}/design.md`
     (R5), and `read_artifact` on the key in the citing artifact's source returns it.
   - Imported `revised`:
     - it is stored canonically, a search or listing hit for the artifact returns it, and the history
       is `[generated, revised]`;
     - a missing `at` or a bare-role `by` fails the entry;
     - a re-run that skips an existing artifact leaves its `revised` unchanged.
   - A descriptor whose frontmatter `sources:` list is in a shape T84 R38 refuses fails only its own
     entry with `validation_error` naming `sources`, after this task's map step has left the list
     alone; the other entries are written.
   - Imported `verified` (R37):
     - `read_artifact` returns the list in file order, and `unverified_since_revised` follows T83's
       rule over the seeded list and the imported `revised`;
     - a `verified` given as one `{by, at}` mapping is returned as a list of one entry, and one with
       no `at` fails the entry naming `verified`;
     - a bare-role `by`, a missing `at` or an offset-naive `at` fails only that descriptor's entry,
       naming `verified`, with no artifact created and the other entries written;
     - a re-run that skips an existing artifact leaves its `verified` unchanged and makes no
       `add_artifact_verification` call.
6. `tests/unit/test_server.py` → `server.py`, through `fastmcp.Client(_app)`.
   - `create_artifact` accepts a `revised` block and forwards it to the inner function, which is
     awaited once with it. Called with `verified`, it still returns `validation_error` naming
     `add_artifact_verification` (T83's test stays).
   - A `migrate_artifacts` call forwards a descriptor's `path` and `content` unchanged, and the tool
     has no parameter for the root (R40).
7. The skill is covered by steps 1 and 3 (its snippet and its text checks) and by the manual checks
   below. Nothing reads `schema.yaml`, so its `generated_at` field rests on the manual checks alone.
8. `tests/unit/test_config.py` → `config.py` (R40). The cases listed for that file in Files to Touch:
   each invalid value fails through `load_settings` with a message naming `MIGRATION_SOURCE_ROOT`, and
   an unset setting reads as absent. It runs before step 9, which needs the setting.
9. `tests/unit/test_tools_migrate_artifacts_path.py` → `migrate_artifacts.py` (R39 to R44). It runs
   after step 5, since the path step is added to the function that step changes, and each case below is
   red before the path step exists. This step proves **AC-91**: with the root set, one call of four
   entries, a document inside the root, a hidden file inside it, a location that climbs out of it and a
   link inside it that leads outside, reads and stores the first exactly as it would be without the
   others, refuses each of the other three, and returns, logs and stores nothing of the files they named. Every test that names a refusal asserts `error`
   `validation_error`, a `message` that names the key, and that the other entries of the call are
   unaffected, in both `dry_run` modes.
   - Exactly one (R39): both keys, and `content: ""` beside a `path`, and neither key, each fail naming
     `path` and `content`, and a spy on the file open shows no file read. A `content` alone behaves as
     before. A `create_artifacts` descriptor carrying `path` and no `content` fails as a descriptor
     missing `content` and reads nothing.
   - The root (R40): unset, the `path` entry fails naming `MIGRATION_SOURCE_ROOT` with
     `reason: "migration_source_root_unset"`, and a `content` entry in the same call is processed.
   - R41, one case table. Refused: `..` out of the root to a file that exists and to one that does not
     (the two messages are equal); an absolute path; a link inside the root to a file outside it (the
     same message again); a link to a directory outside, with a file below it; a hidden component at
     the first and at a deeper level, and `docs/../.env.md`; `a.txt` and a path with no
     extension; a sibling directory whose name begins with the root's (`../proj-other/a.md`); a
     directory named `x.md`; a named pipe named `x.md`, which must not hang the test (run it under a
     timeout); a link inside the root to a hidden file and to a `.txt` file inside the root; a path
     with a NUL character; a lone surrogate in `path` (`"docs/\ud800.md"`); a loop of two links;
     `docs/a.md/b.md`, where `docs/a.md` is a file; a component of 5,000 characters; a UNIX socket named
     `x.md`; a read that raises after the open (patched); an empty string and a `path` that is not a
     string; a file made unreadable (skipped when the suite runs as root); the root removed after start.
     Accepted: `docs/a.md`, `docs/../docs/a.md`, `./docs/a.md`, `docs/NOTES.MD`, `docs/a.markdown` and
     `docs/a.MDX`, a root that itself sits below a hidden directory, and `docs/alias.md`, a link inside
     the root to `docs/a.md`, so that an implementation that refuses every link fails. The test asserts
     that the messages of the file-system cases are equal to one another, that a `path` refused on its
     spelling never reaches the file system (a spy on the resolving call), and, for every refusal, that
     the response holds neither the root nor a resolved path, that the call's other entries are
     processed, and that no refusal answers `internal_error`.
   - R41, the base of `path`: with the working directory changed to another `tmp_path` directory that
     holds a decoy `docs/a.md`, a descriptor with `path: docs/a.md` stores the root's file and never
     the decoy.
   - R42: a file of exactly `MIGRATION_FILE_MAX_BYTES` bytes is read and one byte more fails naming
     `path` and the bound (the test lowers the constant rather than writing a large file), and the
     read never asks for more than the bound plus one byte. A Latin-1 byte fails naming `path`, with
     none of the file in the message. CRLF endings, a byte-order mark and trailing blanks come back in
     the stored object byte for byte.
   - R43: the same text sent as `content` and as `path`, with the same `resolved_sources_map`, gives
     the same dry-run `content` and the same stored object. A descriptor with no map returns only
     `index` and `description` in the dry run. `path` is in no response, in no S3 object metadata, no
     vector metadata and no annotation, and `write_artifacts` is never given it. The description
     prompt holds the file's text, bounded as R10 of `p9-t30-write-artifacts` bounds it. With no text
     model configured, a call whose only description-less descriptor is refused on its `path` does not
     return `configuration_error`, and no text-model call is made for a refused entry. A CRLF file with
     a resolved `sources:` list is rewritten and stored with its line endings kept; if T84 R38's
     scanner does not accept a trailing carriage return, that scanner is corrected, and no newline
     translation is added here. A file edited between a dry run and the live call is stored as edited.
     In a batch of three, one refused entry leaves the other two written.
   - R44: with log capture at DEBUG, a sentinel line placed in every file used above appears in no log
     record, no error message and no response except the dry-run `content` field, including after each
     refusal of R42.

**Manual checks** (each on a fixture repository, against a deployment holding no artifacts under its
write prefix):

- **AC-81**: two files declare `id: plan`. The skill stops, names both, makes no `migrate_artifacts`
  call, and `list_artifacts` is still empty.
- **R1**: with PyYAML unobtainable (`uv` offline, empty cache), the skill stops before any
  `migrate_artifacts` call, shows the command's error, and reads no frontmatter by other means.
- **R3**: a file that another file's source names declares `revised.at` as a bare date. The skill
  stops before any `migrate_artifacts` call and names that file.
- **R3, resumed run**: a Step 3.B run is stopped after one batch, and a `written` entry's file is
  then moved. Started again, the skill does not stop and writes the entries still to write, and the
  Step 4 report lists the moved entry as `written_file_missing`, with any source that names it. The
  same move on a `pending` entry stops the run, kind `missing_file`.
- **R4**: files declaring `Spec-A` and `spec-a`. The skill lists both. A refusal stops the run with
  nothing written; a confirmation continues. In Step 3.B, after a confirmation and a run stopped part
  way, a second start on the same manifest does not list the pair again, and the pair's manifest
  entries carry `case_only_confirmed`.
- **R36**: a fixture with a file carrying `references:`, a source naming an excluded path, a
  relationship whose `to` no file declares, a file outside Git and, in a shallow clone, a file whose
  first commit is the clone's oldest. The skill names all of them in one list before the first call.
  A refusal stops the run with nothing written; a confirmation continues. A fixture with none of
  them is not asked. The relationship stays as written in the stored artifact, and the Step 4 report
  lists it beside the unresolved sources.
- **R5, description**: a 12-file fixture in which one file declares a 400-character `description`.
  The skill sends that entry through the dry run with its declared text, shows the operator the
  280-character text the server returned beside the declared length, and keeps the 400 characters in
  the manifest; it calls no text model for that entry and writes no description of its own. After the
  operator shortens the manifest value to 200 characters, the live call stores those 200. The same
  file in a 5-file fixture (Step 3.A) is sent through one `dry_run=True` call before the confirmation
  and shown the same way.
- **R5, extension**: a producer document `design.markdown` declaring `id: design`, cited by another
  file. It is stored at `{WRITE_PREFIX}/design.md`, and the cited source opens it.
- **R38**: a file declares `status: accepted`. The skill marks the entry `failed`, writes the other
  entries, sends the entry no second time in the run, makes no call with a changed `status`, and the
  Step 4 report lists the file with the server's message and the two ways out. After the operator
  corrects the file, a new run writes it.
- **Story 1**: a producer document declaring `id`, `type`, `status`, `generated` and `revised` is
  migrated. `read_artifact` returns that type, status, `generated` and `revised`, the key is
  `{WRITE_PREFIX}/<id>.md`, `revision_history` holds the two entries in order, and the descriptor the
  skill sent carried any `verified` list the file declared, verbatim (R5, R7).
- **R6**: a tier-3 file with no frontmatter and no date in its name gets its first-commit day, at
  `T00:00:00Z`, as `generated.at` (not its last-commit day); a file outside Git gets today; a declared
  `generated.at` is kept verbatim; an operator edit to `generated_at` in the manifest wins over each.
- **R13**: a source naming an id-less file and one naming an excluded file are each listed once in
  the Step 4 report with their reason, and the stored artifact keeps both entries as written.
  A source that resolved to a file whose own entry then fails for good is listed under
  `target_not_written`, with the citing file and the target's declared id.
- **Story 4**: a file with two `verified` entries. After migration `read_artifact` shows both, and
  after a second run still exactly two, with no `add_artifact_verification` call made.
- **R37**: one file declares a `verified` entry whose `by` is a bare role, and a later file declares a
  valid one. The first file's entry fails naming `verified` and the skill reports it; the second
  file is written with its `verified` list.
- **R40, R45, the setting**: the setting-up skill, run on a fixture project, writes
  `MIGRATION_SOURCE_ROOT` as the absolute project directory into the `arkeology` entry of each of the
  four project-scoped client files, under the key each uses: `env` in `.mcp.json` and
  `.vscode/mcp.json`, `environment` in `opencode.json`, and `[mcp_servers.arkeology.env]` in
  `.codex/config.toml`, and the server starts. Run for an operator who chose Claude Desktop, it writes
  no root into the global entry. With the value changed to a relative path the server
  refuses to start and the message names the setting.
- **R45, no root**: a 12-file fixture against a server with the setting removed. The skill stops after
  its first `migrate_artifacts` call, names `MIGRATION_SOURCE_ROOT` and says the server must be
  restarted, every manifest entry is still `pending`, `list_artifacts` is empty, and no call carried a
  `content`.
- **R41, R45, a refused path**: a 12-file fixture in which one file is `notes.txt` and one is a link to
  a file outside the repository. Both entries fail in the dry run, are marked `failed`, are left out of
  3.B5 and are listed in the Step 4 report with the server's message and the two ways out. The other
  ten are written, and the stored text of each is the file's, byte for byte. No text of the outside
  file appears in the conversation or in the server's stderr.
- **R43, an edit between dry run and write**: after the dry run of a 12-file fixture one file is edited.
  The live call stores the edited text with the description the dry run produced.
- **Baseline (c) and (d)**: a 40-file fixture in Step 3.B. The skill asks no concurrency question,
  calls `migrate_artifacts` three times in 3.B3 and three times in 3.B5, with 15, 15 and 10
  descriptors, names `artifact_concurrency` in every progress line, and uses an operator-given value on
  every later call once the operator names one.

**What each rule rests on.**

- A unit or static test: R1 to R4 and R36 (detection), R8, R11, R12, R14, R15, R17 to R19, R27, R37,
  R39 to R44, Baseline (a) and (b), and R34, R35, R7, R38 and R45 and Baseline (c) and (d) (text
  check). R1 to R4, R5's printed fields, R12 to R15 and R36 are tested through the snippet itself
  (step 1), with the id, timestamp and description-bound rules held to the server's (step 3). What the
  agent does with the snippet's output and with the skill's prose is covered by the manual checks
  only.
- A manual check only: the stops of R1 and R3 before the first call, R4's confirmation and its
  record across a resume, R5, R6, R13's report, R38's report with its two ways out, and R36's
  confirmation and its date list, whose rung record is the skill's own Git step; R45's stop and what it
  tells the operator, and its report of a refused `path`; Baseline (c) and (d) beyond their text.
- The model's obedience alone, a breach being silent and each with its manual check above: R45's
  sending only the paths of files the operator confirmed and never `content` (the server cannot tell a
  confirmed path from another), R5's "never maps or drops" and its never shortening or rewriting a
  declared `description`, R38's never resubmitting a rejected entry with a changed value, the order of R6's rungs, R13's "leaves the
  entry unchanged", R36's naming every finding before the first call, copying the snippet's printed
  fields into the descriptor unchanged (R1), and the Boundaries lines "Never repair a value" and
  "The agent never edits content".

**Integration tests this change breaks:** none.
`tests/integration/test_tools_migrate_artifacts.py` sends neither map key nor `revised` nor
`verified`, and its T79 and T84 descriptor changes land with those tasks. It sends inline `content`,
which stays valid under R39. No integration test is added. The new server behaviour is a content
rewrite, plus metadata keys and annotations (`revision_history`, `verified`, the links) that T79, T80,
T83 and T84 already exercise against real AWS, and a read of local files that touches no AWS service.

**Mutation testing.** T88 changes no file in `only_mutate`. If the history or `verified` seed has to
touch `annotations.py` after all, run `uv run mutmut run` alone, clear `__pycache__`, and triage the
survivors as AGENTS.md describes. R41's confinement check is a gate whose silent failure is a file read
that should have been refused, but it sits outside the two invariants that AGENTS.md names as the
mutation scope, so whether to admit it is the operator's decision (Hand-offs).

### Hand-offs

- **The operator, before dispatch.** Nothing is open on R39 to R45. NFR-18 (Must) and AC-91 were
  finalised on 2026-12-16, and so were the size bound, the extensions and the client files. On
  2026-12-22 the operator decided the last two: R41's one shared message with its `reason` code, and
  R40's and R45's rule that the setting never goes in the Arkeology installation's `.env`.
- **T91 (documentation).** Document `MIGRATION_SOURCE_ROOT` in `README.md` and `SERVER-REFERENCE.md`: an
  optional absolute existing directory, validated at startup; the path form and its precondition that
  the server runs beside the files; that a refused path gives one message for the cases that depend on
  the file system; and the three accepted extensions; and that the setting is set in the project's client
  entry and never in the Arkeology installation's `.env` (R40, R45). Add the `CHANGELOG.md` entry: this
  release's skills need this release's server, and the sync skill updates skills only, so both are updated
  together (the wording is in the T91 row of `p15-t95-snippet-slimming` Hand-offs); and a project set up
  before this release must add `MIGRATION_SOURCE_ROOT` to its client entry before the migration skill can
  run, since the skill stops without it (R45). T95 owns the agents snippet and the setup text it names;
  T91 owns the rest of the setting-up skill's text.
- **The PM (backlog and plan).** When T88 lands, delete backlog row B-17 and the four items that moved
  from row B-20 (the dry-run shape, the empty-answer rule, the concurrency value passed without
  asking, the batches of 15), and remove every cross-reference to them in `plan.md` and the specs, as
  AGENTS.md's Working Conventions require for a completed `B-` item.
- **The PM or architect (`p9-t31a`).** R7 and R8 of `p9-t31a-setting-up-arkeology-skill` (the variables
  the client entry carries, and the client files) are amended by R45: the entry of each project-scoped
  file also carries `MIGRATION_SOURCE_ROOT` under that file's own key, and R45 is the authority for the
  key. The stable spec is revised with the operator's approval when this task lands.
- **The PM (T78's text).** `p15-t78-create-update-split` R25 and its contract row fail a removed
  `overwrite` key in the live call only; R27 here extends that to dry runs, so a note beside them says so
  when this task lands.
- **The contract author (`writing-contracts`).** The `migrate_artifacts` contract edits under Contracts
  are made before the tests of steps 8 and 9.
- **The operator, before dispatch: mutation scope.** AGENTS.md names two invariants as the mutation scope. Decide whether
  the file that holds R41's confinement check joins `only_mutate` as a third, since its silent failure
  is a file read that should have been refused.

## 14. Open Questions

Item 1, on bare-id links on the read surfaces, is gone: the namespace decision removed the question
(section 10). Item 2, on how literally to read FR-69, is answered and recorded under R8.

Item 3, on a `verified` element with no `at`, was decided by the operator on 2026-12-15 and is
recorded under R7 and R37: the skill passes the element as declared, and the server fails that
file's entry naming `verified`. Dropping the element in the skill was rejected, because that would
repair a value.

Item 4, on whether `create_artifact` and `create_artifacts` should also accept `verified`, was
decided by the operator on 2026-12-15 and is recorded under R37: not for now. `verified` keeps its
import-only channel through `migrate_artifacts`, behind `allow_import`, and the question is revisited
when a use for it appears.

What happens to a `sources:` shape the rewrite of R18 cannot edit was decided in
`p15-t84-sources-relationships.md` (R38) and is recorded under R18: the entry fails with
`validation_error` naming `sources`. T88 adds no rule of its own for it.

Item 5, on the size bound of R42, was decided by the operator on 2026-12-16 and is recorded under R42: a
fixed constant `MIGRATION_FILE_MAX_BYTES` of 1,000,000 bytes, which bounds the path form only. Inline
`content` stays unbounded.

Item 6, on the extension of R41, was decided by the operator on 2026-12-16 and is recorded under R41 and
R5: `.md`, `.markdown` and `.mdx`, in any letter case. Other formats stay with backlog item B-23.

Item 7, on the other client files, was decided by the operator on 2026-12-16 and is recorded under R45:
the setting-up skill writes `MIGRATION_SOURCE_ROOT` into every project-scoped client file it writes, and
none into the global Claude Desktop entry, which the skill writes only when the operator chose that
client.

Item 8, on where `MIGRATION_SOURCE_ROOT` is set, was decided by the operator on 2026-12-22 and is
recorded under R40 and R45: in the project's own client entry and never in the Arkeology installation's
`.env`. The rule is documentation only, with no check in the server.

Item 9, on the refusal message and the `reason` code, was decided by the operator on 2026-12-22 and is
recorded under R40 and R41: one identical message for every refusal that depends on the file system, and
`reason: "migration_source_root_unset"` on an entry refused because the setting is unset.
