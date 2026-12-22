---
type: Spec
id: p15-t89-schema-resource
title: T89 — Schema Resource Rewrite
description: Rewrites the arkeology://schema/artifact resource into a field reference in OKF v0.2 terms. It has one entry per artifact field, each giving the field's meaning, type, where it appears and its OKF mapping, plus a section on the in-force view. The entries resolve the names that mean different things in OKF and in Arkeology. The tiers, visibility and query-strategy resources gain the supplied-id key form, link-field redaction and revision-time recency. Tests check the set of entries against the keys of live responses in both directions, and do not depend on the prose wording.
tags: []
status: stable
okf_version: "0.2"
sources:
  - resource: docs/architecture-decisions/adr-2026-09-25-okf-v02-adoption.md
    title: OKF v0.2 Adoption
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/brainstorming/brainstorming-2026-09-17-okf-v02-adoption.md
    title: OKF v0.2 Adoption for Arkeology
    last_modified: 2026-12-15T14:22:58Z
  - resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/planning-artifacts/plan.md
    title: Plan Arkeology
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/contracts/modules/arkeology.resources.md
    title: arkeology.resources
    last_modified: 2026-12-22T16:16:03Z
  - resource: docs/specs/p4-t18-mcp-resources.md
    title: T18 — MCP Resources
    last_modified: 2026-12-15T14:33:23Z
  - resource: docs/specs/p3-t10-list-artifacts.md
    title: T10 — List Artifacts Tool
    last_modified: 2026-11-15T18:56:17Z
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
  - resource: docs/specs/p15-t85-link-gate-withheld.md
    title: "T85 — Cross-Namespace Gate on sources and relationships, with the {withheld: n} Marker"
    last_modified: 2026-12-15T14:24:35Z
  - resource: docs/specs/p15-t86-per-source-freshness.md
    title: "T86 — Per-Source Freshness"
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p15-t87-supplied-ids.md
    title: T87 — Producer-Supplied id Becomes the Artifact Id
    last_modified: 2026-12-15T10:01:45Z
  - resource: docs/specs/p15-t88-migration-frontmatter.md
    title: T88 — Migration Skill for OKF v0.2 Frontmatter
    last_modified: 2026-12-22T14:57:13Z
  - resource: https://github.com/GoogleCloudPlatform/open-knowledge-format/blob/8a8ff87bfd3847c34c9ddd4fbfd9296be2aee4a3/SPEC.md
    title: "Open Knowledge Format (OKF) v0.2 specification — in the deprecated GoogleCloudPlatform/open-knowledge-format repository, pinned to its last commit; OKF now lives in open-knowledge-format/open-knowledge-format"
relationships:
  - to: adr-2026-09-25-okf-v02-adoption
    type: implements
  - to: p4-t18-mcp-resources
    type: amends
generated:
  by: "axians-architect/claude-opus-5.5"
  at: 2026-10-13T19:23:58Z
revised:
  by: "axians-architect/claude-sonnet-5-6"
  at: 2026-12-22T22:42:24Z
verified:
  - by: "human:mlnrt"
    at: 2026-12-15T14:56:37Z
  - by: "axians-architect/claude-opus-5-5"
    at: 2026-12-16T09:42:06Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T11:57:32Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:48Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T22:44:04Z
---

# T89 — Schema Resource Rewrite

## TL;DR

`arkeology://schema/artifact` becomes a field reference. It has one entry per artifact field, and
each entry gives the field's meaning, type, where it appears and its OKF mapping. A further section
explains the in-force view. Five names are open to a wrong reading: an absent `status`, `tier`,
`sources[].id`, `generated.at` and `last_edited_at`. After this task an agent reading any of them
gets the meaning from the resource instead of guessing. Tests check the set of entries against the
keys of the live tool responses, in both directions, and do not depend on the wording (FR-18; the
OKF v0.2 Adoption ADR, `adr-2026-09-25-okf-v02-adoption.md`, `### 8. Tool surface`).

## 1. Problem Statement

T76–T88 replace most of the artifact model. Each of those tasks edited only its own rows of the
schema resource, so the result lists fields by name and type but does not say what they mean or
how they relate to OKF. FR-18 requires the resource to give "what each field means and how an agent
should interpret it". The brainstorming session recorded the risk in its
`## What Changes?` section, under "Agent-facing schema resource": without this, an agent reads
`status` or `sources[].id` by guesswork. Five names are open to a wrong reading:

- OKF §5.4 treats a missing `status` as `stable`, but the filter `status="stable"` does not match a
  missing value.
- Arkeology's `tier` is its access tier, while OKF §5.3 derives a separate trust tier from
  `verified`.
- `sources[].id` is a footnote label, but it looks like an artifact id.
- OKF §5.2 describes `generated.at` as the "last meaningful change", but Arkeology stores the time
  of first authorship there.
- `last_edited_at` is when the server stored the artifact. For an imported document that is the
  import time, not when the content was revised.

This spec replaces R5 of T18 — MCP Resources (`p4-t18-mcp-resources.md`) and amends its R6, R7 and
R9, which R10, R11 and R12 below restate. T18's R1 to R4 and R10 stand. T18 carries a one-line note
to that effect.

The five user stories of this spec are kept as labelled examples under the rules they illustrate
(Story 1 to Story 5); all five are P1. The decisions taken in this spec keep their titles as
labelled **Why** lines on the rules they settle, and the answered question keeps its number (Open
Questions item 1).

## 2. Rules — Structure

### R1 — `arkeology://schema/artifact` is markdown in three parts, with one `` ### `name` `` heading per field and no other heading of that form

The system serves `arkeology://schema/artifact` as markdown with three parts:

- a conventions section;
- one entry per field in the table below, each headed by a level-3 heading whose
  whole text is the field name in backticks (`` ### `status` ``);
- a section on the in-force view.

No other level-3 heading in this resource takes that form.

Example (Story 1, every field has an entry an agent can find):

- Given `arkeology://schema/artifact`, then it has exactly one entry for each field in the table in
  R7, and each entry states the field's meaning, type, where it appears and its OKF mapping.

**Why (One heading per field, four labelled parts):** An agent can find a field by its name, and a
test can collect the set of headings without depending on any prose. A single table was rejected
because the meanings FR-18 asks for do not fit in table cells. One resource per field family was
rejected because the contract fixes five URIs and nothing needs more.

Source: FR-18

### R2 — Each field entry carries the four labelled parts `Meaning:`, `Type:`, `Appears in:` and `OKF:`

Each field entry carries four labelled parts: `Meaning:`, `Type:`, `Appears in:` and `OKF:`.

- `Type` states the shape and whether the field is required, optional or set by the server.
- `Appears in` names the tools that accept the field and the tools that return it.

A test holds the four labels, and holds that `Appears in` names the returning tool for each response
the drift test checks (R8). The Done review holds what `Type` states, the tools that accept the field
and the remaining returning tools.

Source: FR-18

### R3 — Sub-keys of `sources` and `relationships` are described inside their parent's entry

Sub-keys of `sources` and `relationships` are described inside their parent's entry, not as entries
of their own.

Source: FR-18

### R4 — `artifact_schema_content` reads the type list and the two limits it states from their constants

The system reads the recommended type list from `RECOMMENDED_ARTIFACT_TYPES` (T77), the description
limit from `DESCRIPTION_MAX_LENGTH` and the commit-filter cap from
`COMMIT_REFS_VECTOR_METADATA_MAX_ENTRIES`, when the resource is read. It copies none of the three
as a literal.

**Why (Limits come from the code's constants):** A literal in the resource would keep agreeing with
its own test after the server's limit is retuned, and an agent would be told a number the server no
longer uses.

Source: FR-18

### R5 — Every reference to OKF cites a section of v0.2 or names an issue together with its repository

Every reference to OKF cites a section of v0.2 (`§5.1`) or names an issue as "issue #N of the
deprecated `GoogleCloudPlatform/open-knowledge-format` repository".

**Why (Issue numbers belong to the old repository):** OKF now lives in
`open-knowledge-format/open-knowledge-format`, where the same number is another issue. The
specification stays on v0.2 (OKF v0.2 Adoption ADR `### 11. Specification version`).

Source: FR-18

## 3. Rules — Conventions section

### R6 — The conventions section states the actor, timestamp, baseline, comparison, metadata-source, update, unreadable-value and OKF-version conventions

The resource's conventions section states:

- Every `by` is an OKF §7 actor (`<producer>/<version>`, `human:<id>` or `process:<id>`) and is
  stored verbatim.
- Every `at` is ISO 8601 with a UTC offset, and Arkeology writes it as `YYYY-MM-DDTHH:MM:SSZ`.
- `sources[].last_modified` is kept exactly as it was supplied.
- Timestamps are compared as parsed instants, never as strings.
- Metadata comes only from tool parameters. The server never parses the content's frontmatter to
  fill a field.
- An update replaces every field the call omits with its create default. The exceptions: `status`
  is kept unless the call passes `null`; `commit_refs` are merged; `generated`, `archived`
  and `verified` are carried forward by the server, and `revision_history` gains one entry; and
  `type`, `team`, `project` and `tier` must match what is stored. `update_artifact` and
  `update_artifacts` both follow this.
- A field described here is never returned half-read. When a stored value cannot be interpreted,
  `read_artifact` fails with the error code `corrupt_metadata` naming the field. List, search and
  synthesis leave the artifact out, and count it under `skipped_malformed_count` when they read it
  (a filter on the unreadable field can leave it out with no count). A shared artifact of a team
  that has not yet migrated to this release shows up this way: it is counted only when `archived`
  is `"all"`. Branch on the `error` code, never on the message text.
- Section numbers (`§5.1`) refer to OKF v0.2. Issue numbers (`#16`, `#28`, `#32`) refer to the
  repository `GoogleCloudPlatform/open-knowledge-format`, which is deprecated; OKF now lives in
  `open-knowledge-format/open-knowledge-format`.

Source: brainstorming-2026-09-17-okf-v02-adoption D19, D35; OKF §7; FR-75, T78 R8 (the update
bullet); T76 R23 and "How Arkeology Treats Malformed and Ambiguous Persisted Data"
(`adr-2026-09-14-malformed-persisted-data-policy.md`) (the unreadable-value bullet); the OKF v0.2
Adoption ADR `### 11. Specification version` (the version bullet)

## 4. Rules — Field entries

### R7 — Each field entry makes clear what its row states, and may add detail but never contradicts the cited spec

An entry may add detail, but it does not contradict the cited spec. Each row lists what the entry
makes clear. The table is the specification T89 is built to. Once T89 has landed, the contract or
spec that owns a fact governs it, the resource entry follows that owner, and this table is not kept
current.

| Field | The entry SHALL make clear | OKF mapping | Traces to |
|---|---|---|---|
| `artifact_id` | The full key `{namespace}/{id}{file_extension}` that every tool takes and returns. `file_extension` is a create parameter that defaults to `.md`. The key never changes, including on update and retitle. Reads take full keys only: `read_artifact` and `arkeology://artifact/{id*}` refuse a bare id with `validation_error` naming `artifact_id`, which says a full key is required. This is a different answer from `access_denied`, which a foreign artifact the gate refuses still gets. Every link into Arkeology is a full key too, so following one is a read of that key | None (store key) | brainstorming-2026-09-17-okf-v02-adoption D28, FR-75, AC-83; T78, T84; OKF v0.2 Adoption ADR `### 5. Identity` |
| `id` | Optional, and only on create (the single, bulk and migrate tools). It is used verbatim as the bare id, with no suffix, case kept, and never repaired. Form: 1–128 characters from `A-Z a-z 0-9 . _ -`, letter or digit first and last, no `..`. When omitted, the id is generated as the tiers resource describes. Ids that differ only in case are different artifacts. Unrelated to `sources[].id` | Not an OKF v0.2 key; an extension key under §4.1 | brainstorming-2026-09-17-okf-v02-adoption D28, D33, FR-73, AC-76; T87 |
| `type` | Required and free-form. Stored and matched exactly, including case. Unknown values are accepted. The entry lists the recommended display names and points to `arkeology://schema/types`. Cannot change on update | §4.1 `type`, which consumers must tolerate when unknown | brainstorming-2026-09-17-okf-v02-adoption D37, FR-09, AC-77, AC-84; T77 |
| `team`, `project` (two entries) | Required free text naming the owner. Filterable. Cannot change on update | None | FR-09, AC-84 |
| `tier` | `2` means project-local and never readable from another namespace. `3` means permanent and shareable. Cannot change on update. This is Arkeology's access tier, not OKF's trust tier: a reader derives the trust tier from `verified`, and Arkeology never computes or changes it | None; distinct from the §5.3 trust tiers | FR-09, FR-10, brainstorming-2026-09-17-okf-v02-adoption D41 |
| `visibility` | `shared` or `hidden`. Only a tier-3 `shared` artifact is readable from another namespace | None | FR-10 |
| `title` | Required. May change on update; `artifact_id` stays the same | §4.1 `title` (recommended in OKF, required here) | FR-09, AC-83 |
| `description` | Required, at most 280 characters (the value of `DESCRIPTION_MAX_LENGTH`, R4). It is the primary search signal, so write it as a tweet in the present tense and concretely: name the key outcome, the technology involved and any named constraint. Bad: `"Notes from the session on 2024-11-15"`. Good: `"Evaluates three auth strategies for the payments API; recommends JWT with rotating keys; identifies Redis session cache as a dependency"` | §4.1 `description` | FR-09, T95 R1 |
| `tags` | Optional list of strings. Filterable | §4.1 `tags` | FR-09 |
| `archived` | Boolean, always present. Only `archive_artifact` sets it, and an update carries it forward. No tool unsets it, and `purge_archived` deletes archived artifacts. It is the store's archive marker, not a lifecycle state. Filter values: `false` (the default), `true`, `"all"` | None; kept apart from §5.4 | brainstorming-2026-09-17-okf-v02-adoption D21, FR-05, FR-14; T76 |
| `status` | `draft`, `stable`, `deprecated`, or `null` when none was given. The writer sets it on create or update; an update replaces it when it passes `status`, keeps it when it omits `status`, and removes it when it passes `status: null`. `set_artifact_status` changes it alone, and `null` there clears it; this neither re-embeds nor moves `revised`. OKF reads `null` as `stable`, and a `null` artifact is in force, but the filter `status="stable"` matches only a stored `stable`. Never taken from the content's frontmatter | §5.4 `status` | brainstorming-2026-09-17-okf-v02-adoption D22–D24, FR-67, FR-68, FR-75, AC-69, AC-71; T81 R3, T82 |
| `generated` | `{by, at}`, always present: who first wrote the artifact and when. Required on create, with `by` required and `at` optional (the server clock when omitted). Written once and never rewritten. A generated tier-2 id anchors on the UTC day of `generated.at`. Read `generated.at` as first authorship, not as last change: `revised.at` holds the latest change. OKF v0.2 words it differently in §5.1 and §5.2, and Arkeology follows §5.1 (issue #28 of the deprecated `GoogleCloudPlatform/open-knowledge-format` repository) | §5.2 `generated`, read as §5.1 describes it | brainstorming-2026-09-17-okf-v02-adoption D9, D32, D35, FR-69, AC-72; T79 |
| `revised` | `{by, at}` of the latest content revision, or `null` before the first update. Required on `update_artifact`. Moves only on content writes: never on link backfill, archive, lifecycle change, verification or reconciliation. A document created carrying its own `revised`, through `create_artifact`, `create_artifacts` or `migrate_artifacts`, arrives with it. Content recency is `revised.at`, or `generated.at` when `revised` is `null` | Not an OKF v0.2 key; the latest-revision block that the thread on issue #28 of the deprecated `GoogleCloudPlatform/open-knowledge-format` repository converged on | brainstorming-2026-09-17-okf-v02-adoption D19, D35, FR-69, AC-72; T79, T88 |
| `revision_history` | `{by, at}` list, oldest first, with one entry per content write and no length cap. A document created carrying its own `revised` starts with two entries. `read_artifact` always returns it. `list_artifacts` returns it only when called with `include_revision_history=true` | None; entries use §7 actors | brainstorming-2026-09-17-okf-v02-adoption D26, D30, D34, FR-72, AC-75; T80, T88 R8 |
| `verified` | `{by, at}` list in the order recorded, or `[]`. Written only through `add_artifact_verification`, plus one import path: `migrate_artifacts` seeds a producer's list at create (T88 R37). `create_artifact`, `update_artifact` and the bulk create and update tools refuse a `verified` argument, and an update carries the list forward unchanged. Adding an entry neither re-embeds nor moves `revised`. Returned by `read_artifact` only. The latest verification is the one with the greatest `at`, which is not necessarily the last entry. A reader derives OKF's trust tier from this list: no entries means unverified, only non-`human:` actors means machine-confirmed, and any `human:` actor means human-reviewed | §5.2 `verified`, §5.3 | brainstorming-2026-09-17-okf-v02-adoption D41, D44, D45, FR-70, AC-73; T83, T88 |
| `unverified_since_revised` | Boolean, returned by `read_artifact` only. True only when `verified` is non-empty, `revised` is present, and the latest `verified.at` is earlier than `revised.at`. Advisory: it changes no tier and no other field | None; leaves the §5.3 tier alone | brainstorming-2026-09-17-okf-v02-adoption D41, D45, FR-71, AC-74; T83 |
| `sources` | What the artifact was built from (derivation). Each entry is `{resource, last_modified?, id?, title?}`, and any `author`, `usage_count` or `usage_window` is kept as supplied. Sub-keys: `resource` is either a full-key URI, `arkeology://artifact/<namespace>/<id>.<ext>`, or an external URL, an unresolved path or a scope descriptor, stored as given and never followed. A bare `arkeology://artifact/<id>` is accepted as input on every write path and the server expands it, at write, to the writer's own namespace and `.md`. It is never stored and never returned, so a source in another namespace, or under another extension, is cited by full key. The server rewrites bare `arkeology://artifact/` links inside the content it stores the same way. `last_modified` is a snapshot of the source's revision time when this artifact was written, not a live copy. When it is omitted for a readable Arkeology source, it is filled from that source's current `revised.at`, or `generated.at` if never revised. A source is stale when its current time is later than its `last_modified`. `check_synthesis_freshness` reports stale sources of own-namespace `Synthesis` artifacts, and reports a source it cannot judge under `unchecked_sources` with reason `no_baseline` or `unreadable_timestamp`. `id` is a footnote label that joins body citations (`[^label]`) to the entry. It is never an artifact id, so do not resolve it. `title` is a display label. An update replaces the whole list, and omitting it clears the list. A `Synthesis` needs at least one source, an external one included: a create or update that names none is refused. `add_artifact_links` adds entries keyed by `resource`, after a bare one is expanded, and keeps the first one. Returned by `read_artifact` and the create and update responses, and by `list_artifacts` only when called with `include_links=true`. Never a filter. A foreign reader gets entries pointing at artifacts it cannot read removed, with one `{withheld: n}` entry appended that carries the count. That entry has no `resource` and is not a source | §5.1 `sources`; the marker follows the proposal on issue #32 of the deprecated `GoogleCloudPlatform/open-knowledge-format` repository | brainstorming-2026-09-17-okf-v02-adoption D17–D19, D40, D43, D47, D48, FR-20, FR-51, FR-53, FR-77, AC-18, AC-56, AC-57, AC-78; T84–T86 |
| `relationships` | Typed claims about other artifacts (association, not derivation). Each entry is `{to, type, namespace?}`, and any per-edge `generated` or `verified`, or unknown key, is kept as supplied. `to` is always an id, never a path or a full key, and contains no `/`. `namespace` is optional and names the namespace that holds `to`; when it is absent the target is in this artifact's own namespace. The server never adds `namespace` for an own-namespace target. A relationship into another namespace must carry it, and an agent writes one with `add_artifact_links`. The target is `<namespace, or this artifact's namespace>/<to>.md`, so a target stored under another extension cannot be named here and is cited as a source, by full key. `type` is a case-sensitive string, for example `supersedes`, `builds_on` or `amends`. Edges are outbound only. A missing target is not an error. `supersedes` records lineage only: it never removes its target from the in-force view, and only the target's own `status: deprecated` does that. The update, return, filter and `{withheld: n}` rules are the same as for `sources`, except that `add_artifact_links` keys entries on the resolved target key and `type` together, and that a withheld relationship is removed whole, its `namespace` included | Not an OKF v0.2 key; an extension key shaped by the typed-relationships proposal on issue #16 of the deprecated `GoogleCloudPlatform/open-knowledge-format` repository; `namespace` is proposed in a comment of 2026-12-15 on issue #11 of `open-knowledge-format/open-knowledge-format` | brainstorming-2026-09-17-okf-v02-adoption D13, D17, D25, D47, FR-51, AC-70, AC-78; T84, T85 |
| `commit_refs` | Git commit SHAs. They accumulate and are never removed: an update and `add_artifact_links` both merge. `read_artifact` always returns the full list; `list_artifacts` returns it only when called with `include_links=true`. The `commit_refs` filter applies AND semantics, with or without `include_links`, and sees only each artifact's 20 most recent (the value of `COMMIT_REFS_VECTOR_METADATA_MAX_ENTRIES`, R4) | Outside OKF's scope | FR-09, AC-57, C-07; T84; p3-t10-list-artifacts R11 |
| `content` | The markdown body as written, frontmatter included, stored as supplied except for `arkeology://artifact/` links. At write, each one (in the frontmatter `sources:` list, block or flow style, and in body links) is rewritten to a full key with no `#fragment` and no `?query`: a bare `arkeology://artifact/<id>` is expanded to its full key, and a full key keeps its key. A body link's fragment is not lost, because it moves to a note right after the link, ` ("<fragment>" section)`. A frontmatter value's fragment is dropped, and so is a query anywhere. A link inside code, fenced or inline, is left as written. Returned by `read_artifact`, `synthesise_artifacts` and `arkeology://artifact/{id*}`. Where frontmatter and a field disagree, the field is the store's record. A foreign reader gets the `sources:` and `relationships:` frontmatter blocks redacted with the same marker. An own-namespace reader gets the bytes as stored. To refer to another artifact the content mentions, link it by its `arkeology://artifact/` URI, not by a file path | §4 concept document | brainstorming-2026-09-17-okf-v02-adoption D49, FR-10, AC-78; T81, T83, T84, T85 |
| `last_edited_ulid` | Opaque server token that changes only on create and update. Pass it as `if_match` to `update_artifact`, which then fails with `conflict` if the artifact has changed since. It is not provenance and is not comparable with `revised.at` | None | brainstorming-2026-09-17-okf-v02-adoption D19, FR-75, AC-86; T78, T79 |
| `last_edited_at` | On search, synthesise and `propose_commit_links` results: when Arkeology stored the latest create or update, derived from `last_edited_ulid` (`null` if it cannot be parsed). This is storage time, so for an imported document it is the import time. Judge recency by `revised.at` or `generated.at` instead | None | brainstorming-2026-09-17-okf-v02-adoption D19; T79 |

Examples (Story 2, overloaded names are disambiguated):

- Given an agent reading `sources[].id`, then the resource says it is a footnote label and not an
  artifact id.
- Given `tier: 3`, then the resource says this is Arkeology's access tier and not OKF's trust tier.
- Given `generated.at`, then the resource says it is the time of first authorship and that
  `revised.at` holds the latest change.
- Given `status: null`, then the resource says OKF reads a missing status as `stable`, that the
  artifact is in force, and that `status="stable"` does not match it.
- Given `artifact_id`, then the resource says reads take full keys only, and that a bare id returns
  `validation_error` naming `artifact_id`.
- Given `relationships[].to`, then the resource says it is always an id, that `namespace` names the
  namespace that holds it, and that an absent `namespace` means this artifact's own.
- Given `content`, then the resource says a stored `arkeology://artifact/` link carries no `#fragment`
  and no `?query`, and that a body link's fragment is kept as a note after the link.

Example (Story 4, a foreign reader understands the marker):

- Given a foreign artifact whose `sources` ends in `{withheld: 2}`, then the resource says two
  entries were removed because they point at artifacts this reader cannot read, and that the
  marker is not a source.

**Open Questions item 1 — Resolved 2026-10-13 — keep the clause for a create that carries
`revised`.** The operator accepted importing `revised` and FR-69 was reworded to match. Since
2026-12-15 the clause covers any create that carries the document's own `revised`, not
`migrate_artifacts` alone (T88 R8). *Original question:* the import clause of `revised`. The
`revised` entry says a document created carrying its own `revised`, through `create_artifact`,
`create_artifacts` or `migrate_artifacts`, arrives with it, following T88's Decision 1. T88's Open
Question 2, on how literally to read FR-69, is answered. Had it been decided the literal way, that
one clause would go; nothing else in the entry changes.

Source: FR-18, FR-09

### R8 — The headings are exactly the artifact's fields: every key of a live response has an entry, and every entry names a key of one

(Story 1, continued) Given the artifact the drift test creates, the `` ### `name` `` headings of
`arkeology://schema/artifact` equal, as sets:

- the keys of its `read_artifact` response;
- the keys of its `search_artifacts` entry other than `score`;
- the headings that are parameters of `create_artifact`, read from its signature (today only `id`).

Every key of the other places a field appears is a heading too, with the per-call keys excluded: its
`list_artifacts` entry (revision history and links requested), its `synthesise_artifacts` entry and
the `create_artifact` response. An entry whose field no response carries any more fails the check,
and so does a response key with no entry.

**Why (What counts as a field):** The definition is written once, in the first invariant under
`### Contracts` below, and R8 and the tests use it. `file_extension` and `if_match` are call
parameters: the first ends `artifact_id` and the second carries `last_edited_ulid`, so each is
described inside that field's entry and has none of its own. `unchecked_sources` appears only to
explain `last_modified`. The in-force view is a query rule, not a field, so it gets a section.

**Why (Completeness is checked against live responses, both ways):** FR-18 says "always-current".
In practice that breaks when a later task adds a response key and leaves the resource alone, and
also when it removes or renames a field and leaves its heading in place, because a hand-kept list of
names agrees with the headings it was copied from. The test therefore owns no list of names: it
derives the expected set from real responses and compares in both directions. It also checks, for
every key of each response, that the key's entry names the tool that returned it.

Source: FR-18

## 5. Rules — In-force view section

### R9 — The in-force view section states what in force means, where the view applies, and how each filter value changes it

The resource's in-force view section states:

- In force means `status` is not `deprecated` and `archived` is `false`. An artifact in `draft`, or
  with no status, is in force.
- The in-force view is the default for `search_artifacts`, `list_artifacts`,
  `synthesise_artifacts` and `arkeology://artifacts`. `read_artifact` and
  `arkeology://artifact/{id*}` apply no view.
- `archived` takes `false` (the default), `true` or `"all"`.
- `status`, when omitted or `null`, applies the in-force lifecycle rule. A `null` filter does not
  select artifacts with no status. `"all"` drops that rule, and `draft`, `stable` or `deprecated`
  match exactly.
- `exclude_drafts=true` drops drafts from the result, and is rejected together with
  `status="draft"`. To get what OKF reads as stable, a stored `stable` or no status at all, leave
  `status` out and pass `exclude_drafts=true`.
- Full lineage is `archived="all"` with `status="all"`.
- Whether an artifact is in force depends only on its own `status` and `archived`. A `supersedes`
  edge never excludes anything.

Example (Story 3, an agent asks for the view it means):

- Given the in-force section, then an agent can build the default call, the full-lineage call
  (`archived="all"` with `status="all"`), the exclude-drafts call and the call for what OKF reads as
  stable, and knows that `supersedes` never removes an artifact from the default view and that
  `status=null` is the same as leaving `status` out.

Source: FR-04, FR-67; brainstorming-2026-09-17-okf-v02-adoption D23–D25

## 6. Rules — The other schema resources

### R10 — `tiers_schema_content` states that a supplied `id` replaces both generated formats

`tiers_schema_content` states that a supplied `id` replaces both generated formats. The key is then
`{WRITE_PREFIX}/{id}{file_extension}`, verbatim, with no hash and no date anchor.

Source: FR-18; brainstorming-2026-09-17-okf-v02-adoption D28, D32; T87

### R11 — `visibility_schema_content` states that the gate also applies inside link fields

`visibility_schema_content` states that the gate also applies inside link fields. For a foreign
reader, entries in `sources` and `relationships`, and in the matching frontmatter blocks of
returned content, that point at artifacts the reader cannot read are removed whole, a relationship's
`namespace` included, and one `{withheld: n}` entry is added per list.

Source: FR-18; brainstorming-2026-09-17-okf-v02-adoption D47–D49; T85

### R12 — `query_strategy_content` tells agents to judge recency by `revised.at`, or `generated.at` when `revised` is `null`, rather than `last_edited_at`, and points to the in-force view

`query_strategy_content` tells agents to judge recency by `revised.at`, or `generated.at` when
`revised` is `null`, rather than `last_edited_at`. Its line describing the artifact resource
describes the field reference. Its listing step says "in-force" where it now says "active", and one
sentence says that list, search and synthesis return the in-force view by default and that
`status="all"` (with `archived="all"` for archived artifacts) widens it, as the in-force view section
of `arkeology://schema/artifact` explains.

**Why (Recency moves from `last_edited_at` to `revised.at`):** `last_edited_at` is when the server stored
the artifact, so every imported document would look freshly edited. OKF §5.2 says consumers use
the content's change time "to tell a recent edit from a stale fact". In Arkeology that time is
`revised.at`, falling back to `generated.at`, which is the same order Studio uses (T79) and the
same effective time freshness uses (T86).

Source: FR-18

### R13 — `_SCHEMA_RESOURCES` describes `arkeology://schema/artifact` as the field reference

`_SCHEMA_RESOURCES` describes `arkeology://schema/artifact` as the field reference: meaning, type,
where each field appears, its OKF mapping, and the in-force view.

Source: FR-18

### R14 — None of the five resources names, as a code span, a name AC-80 lists as removed

None of the five resources names, as a code span, any name that AC-80 lists as removed:
`references`, `source_artifacts`, `author_role`, `date`, `timestamp`, `link_metadata`, the names of
the two write tools T78 replaces, `overwrite`, `active`, `inactive` or `commit_sha`, the former
parameter of `propose_commit_links`, which T84 removes from the commit-link text. A name inside braces is the
placeholder of a key format, such as `{date}` in the tier-2 key, and does not name the removed
field.

Example (Story 5, no removed name is taught):

- Given any of the five schema resources, then none names a name that AC-80 lists as removed.

**Why (Removed names are not documented):** The AC-80 rejection already names the replacement, and the
**Breaking** CHANGELOG entry (T91) carries the mapping. A list of old names in the resource would
grow with every release and keep dead names in every agent's context.

Source: FR-18

## 7. Boundaries

**Always:**
- Describe the target state.
- Spell every field, parameter and tool name exactly as the tools do.
- Read the type list and the two limits from their constants (R4).

**Ask First:**
- Adding, removing or renaming a schema resource URI.
- Changing the `` ### `name` `` heading form, which the tests depend on.
- Documenting any removed name.

**Never:**
- State behaviour that T76–T88 do not define. The resource describes; it decides nothing.
- Change any tool, response, contract-defined semantics or data resource.
- Edit README, SERVER-REFERENCE or AGENTS.md (T91), or the agents snippet and its shipped copy (T95).

AC-80 does not apply to this task: T89 removes no parameter, field or tool name.

## 8. For the developer agent

T89 lands after T76–T88. It edits `resources.py` and `tests/unit/test_resources.py` as those tasks
leave them. The order is: contract amendment, then tests (confirmed failing), then `resources.py`.

### Files to Touch

| File | Action | Notes |
|---|---|---|
| `docs/contracts/modules/arkeology.resources.md` | Modify | First, before any test: the bullets under `### Contracts` |
| `tests/unit/test_resources.py` | Modify | Replace every test that asserts the layout or the rows of `artifact_schema_content`, those that T76, T77, T79, T81 and T84 added included, with the tests below. Keep the tests that T77, T78, T79 and T84 added for the tiers, types and query-strategy text |
| `src/arkeology/resources.py` | Modify | Rewrite `artifact_schema_content`, interpolating `DESCRIPTION_MAX_LENGTH` and `COMMIT_REFS_VECTOR_METADATA_MAX_ENTRIES` from `artifact.py`. Add one paragraph each to `tiers_schema_content` and `visibility_schema_content`. Change the recency step, the listing step and the artifact line in `query_strategy_content`. Change the artifact description in `_SCHEMA_RESOURCES` |

No other source file changes. `tests/unit/test_data_resources.py` is not affected.

### Contracts

- `modules/arkeology.resources.md`, `### register_resources`, Invariants:
  - Every field has an entry in `arkeology://schema/artifact`. A field is anything stored on or
    returned for an artifact: every key of a `read_artifact` response, of a `list_artifacts`,
    `search_artifacts` or `synthesise_artifacts` entry and of a create or update response, and the
    create parameter `id`. A key that describes one call and not one artifact is not a field:
    `score`, `skipped_malformed_count`, `truncated`, `included`, `sections_indexed`,
    `failure_logged` and the freshness report lists. The parameters `file_extension` and
    `if_match` are described inside `artifact_id` and `last_edited_ulid`.
  - No schema resource names an AC-80 removed name.
  - A change that adds, removes or renames an artifact field, or changes its meaning, type, update
    rule or where it appears, amends its entry in the same change.
  - Add this spec to the contract's `sources`.
- The purity invariants of `register_resources` are unchanged.

No other contract changes.

### Testing Approach

TDD: contract amendment, then test file first and confirmed failing, then `resources.py`. No
acceptance criterion cites FR-18 except AC-92, which covers only FR-18's static server statement and is
built by T95, so the tests below, with the Done review, prove the rest of FR-18 and plan.md's T89 Done
condition. No file in the mutation `only_mutate` scope is touched, so no mutation run is
needed.

**Matching.** A table marks each token as a name or as text.

- A name is a field, parameter, tool or enum name. It matches when a backtick code span of the
  section contains it with a non-identifier character, or the span's edge, on both sides. Identifier
  characters are letters, digits and `_`. So `withheld` matches inside `{withheld: n}`, and `id` does
  not match inside `artifact_id`.
- Text is any other token. It matches as a plain substring of the section.

A section is the text up to the next heading of the same or a higher level. Every token check, the
in-force and conventions checks included, is made on its own section and not on the whole resource.

1. `tests/unit/test_resources.py` → `src/arkeology/resources.py`:
   - **Field set (Story 1).** The `` ### `name` `` headings parsed from `artifact_schema_content()`
     equal, as sets, the keys of a live `read_artifact` response, plus the keys of a live
     `search_artifacts` entry other than `score`, plus the headings that are parameters of
     `create_artifact` (read from its signature; today only `id`). The test owns no list of names.
     A heading no live key explains fails it, and so does a live key with no heading.
   - **Four parts.** Each entry's section, which runs to the next heading, contains `Meaning:`,
     `Type:`, `Appears in:` and `OKF:`.
   - **Key tokens per entry.** A test-owned table maps each field to tokens its section must
     contain. The interpretive ones (Stories 2 and 4) are:

     | Field | Names | Text |
     |---|---|---|
     | `status` | `draft`, `stable`, `deprecated`, `null`, `set_artifact_status` | `§5.4` |
     | `archived` | `archive_artifact`, `"all"` | |
     | `generated` | `revised` | `§5.2`, `§5.1` |
     | `revised` | `update_artifact` | |
     | `verified` | `add_artifact_verification`, `migrate_artifacts` | `§5.3`, `human:` |
     | `unverified_since_revised` | `verified` | |
     | `revision_history` | `include_revision_history` | |
     | `sources` | `resource`, `last_modified`, `id`, `title`, `withheld`, `unchecked_sources` | `footnote`, `§5.1`, `arkeology://artifact/` |
     | `relationships` | `to`, `type`, `namespace`, `supersedes`, `withheld` | `#16` |
     | `tier` | `verified` | |
     | `artifact_id` | `validation_error`, `read_artifact`, `file_extension` | |
     | `last_edited_ulid` | `if_match` | |
     | `last_edited_at` | `revised.at` | |
     | `type` | | every name in `RECOMMENDED_ARTIFACT_TYPES` |
     | `description` | | `str(DESCRIPTION_MAX_LENGTH)`, `primary search signal`, `present tense`, `Bad:`, `Good:` |
     | `commit_refs` | | `str(COMMIT_REFS_VECTOR_METADATA_MAX_ENTRIES)` |
     | `content` | | `fragment`, `not by a file path` |

   - **In-force view (Story 3).** The in-force section contains the names `exclude_drafts`, `"all"`,
     `deprecated`, `supersedes` and `null`.
   - **Conventions.** The conventions section contains `§7`, `human:` and `process:` as text, the
     names `update_artifact`, `corrupt_metadata` and `skipped_malformed_count`, and `0.2` as text.
   - **Removed names (Story 5).** For each of the five content functions, no code span contains an
     AC-80 name under the name matcher, a name inside braces excepted (R14). This test, and the
     registration test, guard what earlier tasks already did: they are green from the start.
   - **Other resources.** The tiers content contains `{id}` as text, from the supplied-id key. The
     visibility content contains the name `withheld`. The query-strategy content contains the name
     `status="all"`. The step of `query_strategy_content` that names `last_edited_at` exists and also
     names `revised.at` and `generated.at` (red until R12 lands: T84's synthesis write-back step
     already names `revised.at`, so a bare `revised.at` check would pass without R12).
   - **Registration.** The `_SCHEMA_RESOURCES` description of `arkeology://schema/artifact`
     contains `OKF` as text.
   - **Drift against live responses (Story 1).** Using the conftest moto fixtures and
     `FakeBedrockClient`, as `tests/unit/test_data_resources.py` does, create one artifact. Then:
     - call `read_artifact`, `list_artifacts(include_revision_history=True, include_links=True)`,
       `search_artifacts` (with the artifact's own title as the query, so the fake's hash-derived
       embedding ranks it) and `synthesise_artifacts`, and assert that each of the last three
       returned the created artifact, before any key is compared;
     - every key of the `read_artifact` response, of the three entries and of the `create_artifact`
       response, other than the per-call keys the definition of a field excludes, is a heading;
     - for every such key, the heading's entry names the tool that returned it, as a code span, in
       its `Appears in:` part.
   - The registration test (five URIs) and the tests T77, T78, T79 and T84 added for the tiers,
     types and query-strategy text stay unchanged.

**Held by the Done review, not by a test:** what `Type:` states and the tools that accept a field
(R2); that the type list and the two limits are read from their constants and not copied, since the
tests hold only their current values (R4); R5; and the bullets of R6 that carry no token: the `at`
format, the verbatim `last_modified`, the parsed-instant comparison and the metadata source.

**Integration tests:** none read a schema resource, so none break.

**Review (Done condition):** before marking the task done, check the rendered resource field by
field against the OKF v0.2 Adoption ADR (`adr-2026-09-25-okf-v02-adoption.md`, `## Decision`) and
the cited specs, and record the result in the PR.
