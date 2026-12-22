---
type: Spec
id: p15-t95-snippet-slimming
title: "T95 — Snippet Slimming: Behaviour Stays in the Project, Mechanics Move to the Server"
description: "The AGENTS.md snippet that setup copies into every project shrinks to what only the project can say, in plain words naming no tool, parameter or field; type table, description guidance, tier selection, query strategy and synthesis move to the schema resources, the commit-link mechanics to the query-strategy resource and the tool descriptions, and a static server instructions string carries the triggers an agent must act on unprompted, because no host is documented to read a resource at session start. The marker stays but carries a snippet revision instead of a release version, so a project is offered a refresh only when the snippet's text changed. The task also builds the snippet, setup, sync, installer and validator rules the Phase 9 specs state and the code lacks, and drops the sync pre-approval, which Claude Code was observed not to match. The pipeline rules name only what the write tools return today, and the two dead T31 validation files are deleted."
tags: []
status: stable
okf_version: "0.2"
sources:
  - id: requirements
    resource: docs/planning-artifacts/requirements.md
    title: "Arkeology — Requirements"
    last_modified: 2026-12-22T22:42:24Z
  - id: vision
    resource: docs/planning-artifacts/vision.md
    title: "Arkeology — Persistent Artifact Memory"
    last_modified: 2026-11-09T09:27:45Z
  - id: plan
    resource: docs/planning-artifacts/plan.md
    title: Plan Arkeology
    last_modified: 2026-12-22T22:42:24Z
  - id: backlog
    resource: docs/planning-artifacts/backlog.md
    title: Backlog
    last_modified: 2026-12-16T09:40:02Z
  - id: b20-mapping
    resource: .docs/b20-mapping.md
    title: B-20 mapping of unowned rules to Phase 15 tasks (scratchpad)
  - id: architecture-review
    resource: .docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md
    title: "Architecture review — Arkeology, plan phases 9, 10 and 12"
    last_modified: 2026-11-15T16:30:41Z
  - id: adr-commit-traceability
    resource: docs/architecture-decisions/adr-2026-06-16-artifact-commit-traceability.md
    title: Artifact Commit Traceability — ULID Timestamps, Vector-Only Commit Links, and Agent-Driven Protocol
    last_modified: 2026-11-15T19:56:23Z
  - id: spec-t31a
    resource: docs/specs/p9-t31a-setting-up-arkeology-skill.md
    title: T31a — Setting-Up-Arkeology Skill
    last_modified: 2026-11-15T20:28:28Z
  - id: spec-t31b
    resource: docs/specs/p9-t31b-migration-skill-exclusion-gate.md
    title: T31b — Migration Skill Exclusion Gate and ADR Gate Removal
    last_modified: 2026-11-15T20:19:59Z
  - id: spec-t33c
    resource: docs/specs/p9-t33c-install-script.md
    title: T33c — Install Script
    last_modified: 2026-11-15T20:19:59Z
  - id: spec-t33d
    resource: docs/specs/p9-t33d-copilot-adapter.md
    title: T33d — Copilot Adapter
    last_modified: 2026-11-15T20:19:59Z
  - id: spec-t34
    resource: docs/specs/p9-t34-sync-arkeology-plugin.md
    title: T34 — sync-arkeology-plugin
    last_modified: 2026-11-15T20:19:59Z
  - id: spec-p15-t78
    resource: docs/specs/p15-t78-create-update-split.md
    title: T78 — Split Writing into create_artifact / update_artifact; Drop overwrite
    last_modified: 2026-12-22T14:58:42Z
  - id: spec-p15-t84
    resource: docs/specs/p15-t84-sources-relationships.md
    title: "T84 — sources + relationships in One Structured Annotation; link_metadata → add_artifact_links"
    last_modified: 2026-12-22T22:42:24Z
  - id: spec-p15-t88
    resource: docs/specs/p15-t88-migration-frontmatter.md
    title: T88 — Migration Skill for OKF v0.2 Frontmatter
    last_modified: 2026-12-22T14:57:13Z
  - id: spec-p15-t89
    resource: docs/specs/p15-t89-schema-resource.md
    title: T89 — Schema Resource Rewrite
    last_modified: 2026-12-22T22:42:24Z
  - id: spec-p15-t90
    resource: docs/specs/p15-t90-store-migration.md
    title: T90 — Store Migration Skill and Command
    last_modified: 2026-12-22T21:27:35Z
  - id: spec-p4-t18
    resource: docs/specs/p4-t18-mcp-resources.md
    title: T18 — MCP Resources
    last_modified: 2026-12-15T14:33:23Z
  - id: spec-p10-t37
    resource: docs/specs/p10-t37-propose-commit-links.md
    title: T37 — propose_commit_links Tool
    last_modified: 2026-12-22T22:42:24Z
  - id: spec-p10-t40
    resource: docs/specs/p10-t40-migration-skill-commit-refs-backfill.md
    title: T40 — Migration Skill commit_refs Backfill Options
    last_modified: 2026-11-15T20:19:59Z
  - id: spec-p12-t49
    resource: docs/specs/p12-t49-link-metadata.md
    title: T49 — link_metadata Tool (generalizes and supersedes link_commit)
    last_modified: 2026-11-15T20:28:28Z
  - id: spec-p3-t15
    resource: docs/specs/p3-t15-partial-write-failure-log.md
    title: T15 — Partial Write Failure Log
    last_modified: 2026-11-12T21:20:24Z
  - id: contract-resources
    resource: docs/contracts/modules/arkeology.resources.md
    title: arkeology.resources
    last_modified: 2026-12-22T16:16:03Z
  - id: contract-propose-commit-links
    resource: docs/contracts/modules/arkeology.tools.propose_commit_links.md
    title: arkeology.tools.propose_commit_links
    last_modified: 2026-12-22T17:00:50Z
  - id: contract-link-metadata
    resource: docs/contracts/modules/arkeology.tools.link_metadata.md
    title: arkeology.tools.link_metadata
    last_modified: 2026-12-22T21:27:35Z
  - id: mcp-lifecycle
    resource: https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle
    title: Model Context Protocol specification 2025-06-18 — Lifecycle (the optional instructions field of the initialize result)
  - id: mcp-resources
    resource: https://modelcontextprotocol.io/specification/2025-06-18/server/resources
    title: Model Context Protocol specification 2025-06-18 — Resources (application-driven)
  - id: claude-code-mcp
    resource: https://code.claude.com/docs/en/mcp.md
    title: Claude Code documentation — Connect Claude Code to tools via MCP (server instructions, resources, description limits)
  - id: claude-code-permissions
    resource: https://code.claude.com/docs/en/permissions.md
    title: Claude Code documentation — Configure permissions (how a Bash rule matches)
  - id: opencode-mcp
    resource: https://opencode.ai/docs/mcp-servers/
    title: opencode documentation — MCP servers (instructions, resource tools)
  - id: codex-mcp
    resource: https://developers.openai.com/codex/mcp
    title: Codex documentation — Model Context Protocol (instructions field)
  - id: vscode-mcp
    resource: https://code.visualstudio.com/api/extension-guides/ai/mcp
    title: VS Code documentation — MCP developer guide (resources attached by the user)
relationships:
  - to: p9-t31a-setting-up-arkeology-skill
    type: amends
  - to: p9-t31b-migration-skill-exclusion-gate
    type: amends
  - to: p9-t34-sync-arkeology-plugin
    type: amends
  - to: p9-t33c-install-script
    type: amends
  - to: p9-t33d-copilot-adapter
    type: builds_on
  - to: adr-2026-06-16-artifact-commit-traceability
    type: amends
  - to: p15-t78-create-update-split
    type: builds_on
  - to: p15-t89-schema-resource
    type: builds_on
generated:
  by: "axians-architect/claude-sonnet-5-5"
  at: 2026-12-16T12:30:36Z
revised:
  by: "axians-architect/claude-sonnet-5-6"
  at: 2026-12-22T22:42:24Z
verified:
  - by: "axians-architect/claude-sonnet-5-5"
    at: 2026-12-17T09:34:01Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T11:57:32Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:48Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T22:44:04Z
---

# T95 — Snippet Slimming: Behaviour Stays in the Project, Mechanics Move to the Server

## TL;DR

The `AGENTS.md` snippet that setup copies into every project shrinks to what only the project can
say — what must never be written, how ADRs are kept, what to do after a commit and in a pipeline —
in plain words that name no tool, parameter or field. Everything that does name one moves to text
the server owns and can change without touching a project: the tool descriptions, the schema
resources and, new, a static instructions string the server sends when a client connects, which
carries the triggers an agent must act on unprompted because no host is documented to read a
resource at the start of a session. The marker stays but now carries a snippet revision instead of a
release version, so a project is offered a refresh only when the snippet's text changed. Developer
agents and operators stop having every installed copy go wrong at each rename (NFR-12, FR-18, FR-23, FR-24, FR-45).

## Points to decide

Read these first; the rules serve them. Each carries a recommendation and what it costs.

1. **Behaviour stays in the project's copy, mechanics move to the server (R1, R2, R4, R5).**
   Recommended. Gain: no later rename makes a copy wrong, because the copy names nothing that
   changes. Cost: an agent that never reads a resource loses the type table and the query examples;
   the tool descriptions and the server instructions (R7) carry the minimum it needs.
2. **An agent cannot be relied on to read a resource at session start, so no rule may depend on it
   (R6). This answers B-18's first question: no.** No host's documentation says an agent reads a
   resource unprompted at session start, and VS Code with Copilot documents the opposite. The
   triggers therefore go in the snippet and, as the one addition beyond B-18's frame, in a static
   server instructions string (R7), documented as delivered by Claude Code, opencode and Codex. Strike
   R7 and nothing else changes. Delivery elsewhere is unverified (Resolved Question 2).
3. **The stamp shrinks; it is not retired (R8, R9, R10). This answers B-18's second question.** The
   marker and the refresh on the operator's yes stay, because a project's copy is the one text the
   server cannot update. The stamp becomes a snippet revision, an integer that moves only when the
   text does. Cost: one more number to keep honest, guarded by a test that catches a forgotten bump.
4. **After a partial confirmation the caller still adopts the proposal's cursor (R5).** T84 left this
   to the protocol. Decided by the operator on 2026-12-16 (the Architect's recommendation): adopt it after any successful link, and also when the proposal was
   empty or the operator confirmed none. Cost: an entry the operator left out is found again only by a
   proposal with no bound, which the operator can ask for, and which the caller then makes with no
   `since_ulid` whatever cursor it holds (R4, R5).
5. **The setup skill keeps its shipped step order (R13, Resolved Question 1).** AGENTS.md at Step 5,
   restart and health check at Step 6, so one restart loads the server entry and the instructions
   file. Cost: T31a's text changes to match, and it flagged this itself.
6. **The installer writes no pre-approval for the sync pull (R11).** The operator's check of 2026-12-16 found
   that Claude Code does not match a rule written with `~`, nor a rule written with the full home path
   against a command written with `~`. The operator chose to drop the pre-approval: one prompt per sync.
7. **Requirement rows need an operator-confirmed amendment (Hand-offs):** NFR-12,
   FR-24 and FR-45 (done 2026-12-16), and FR-35 and AC-47 (R11, done 2026-12-16). The operator confirmed
   on 2026-12-17 the further wording of FR-23 and AC-21 (the copy's guidance is compared by revision,
   as FR-24 and FR-45 already do), FR-24 (the guidance is written before the health check, the step
   order R13 keeps), NFR-12 (the pipeline rules may name the one repair call and the result fields
   they act on), FR-18 (one sentence for the static server instructions of R7) and the clean-up of
   NFR-12, FR-31, FR-35 and AC-47; the architect applies them in `requirements.md` in the same pass.
   On 2026-12-22 the operator confirmed two further amendments, which the architect applied: FR-24 (a
   copy that records a later revision is left unchanged, R9) and FR-18 (a length bound of 1,024 characters
   on the statement, checked by the new AC-92).
8. **The pipeline rules name only what the write tools return today (R3).** The operator chose this on
   2026-12-17 over building a `failure_logged` flag and a per-user log location in this phase. Cost:
   with no per-user default to name, the rule tells the pipeline to set its own log location (the
   architect's consequence of that ruling), and a later task that builds the flag lets the rule use it
   at the price of a revision bump (R12, B-25).
9. **A migration's writes are never on the session's commit list (R4).** The operator chose this on
   2026-12-17, together with letting the operator drop an artifact for good by saying it belongs to no
   commit. Cost: a migration's links stay the migration skill's own choice, and a session summary the
   operator never wants linked needs one sentence once, not at every commit.
10. **A re-run of setup leaves a newer snippet alone (R9).** The operator chose this on 2026-12-22. Gain:
    a skill that lags behind a teammate's committed refresh cannot downgrade it, and the teammate's next
    run does not offer to undo it. Cost: one more branch in setup, and FR-24 gains one clause.
11. **A proposal from the beginning is asked for first (R4, R5).** The operator chose this on 2026-12-22.
    When a session has no list and no cursor, the agent asks whether to propose from the beginning,
    because that proposal has no cap and covers the whole namespace. The operator's explicit request for
    what was never linked is not asked about. Cost: one question on a rare path.

## 1. Problem Statement

Setup copies `references/agents-snippet.md` into a project's `AGENTS.md` once. The copy names the
write and link tools, their parameters and a cursor protocol, and it carries the artifact type table,
the tier rules, query examples and a synthesis workflow. Phase 15 renames or removes most of what it
names: the two write tools, `source_artifacts`, `link_metadata`, the `commit_sha` of
`propose_commit_links` and the cursor in the link response. Every installed copy is wrong from the
release on. The server rejects a removed name with `validation_error` naming the replacement (AC-80),
so a stale copy fails loudly, not silently, but each failure costs a turn, the agent keeps the stale
text in its context, and every later rename repeats it.

B-18 asked two questions before the renaming release: whether an agent reliably reads a resource
at session start, and whether the stamp-and-refresh machinery survives slimming. No marker or stamp
has ever shipped — release 0.7.1 is the newest and its snippet has none — so every installed copy is
unmarked, and the marker's spelling and meaning can still change at no cost. `p9-t31a` R36 calls a
change after shipping hard to reverse.

B-20's snippet, setup, sync, installer and validator rows are rules the stable Phase 9 specs state and
the code does not meet; `p9-t31a` R27 and R26 and R28 have no owner. They are skill and script text
that this task edits anyway, so it builds them. Two of them are changed here: the stamp (R8) and the
commit protocol, which `p15-t84` changes and which this task must carry (R4, R5).

Rules of another spec are always written with its short id, for example `p9-t31a` R36.

## 2. Ordering

- **Follows** the task that removes the fourth annotation operation: both edit the setup skill's
  `SKILL.md`. The plan numbers it.
- **Blocks** T88, whose rows describe the migration skill's `SKILL.md` as it stands after this task's
  baseline, and T91, which no longer renames anything inside the snippet because the snippet names
  nothing that is renamed.
- **This spec must be accepted before T84 starts.** `p15-t84` changes the post-commit protocol, and
  R4 and R5 decide where it lives and what it says. Implementing this task relative to T84 is free:
  the snippet and the server instructions name no tool, and the protocol text is T84's to write.
- Phase 15 ships as one release. No release ships with a block missing whose destination has not landed
  (R1, Boundaries): this task lands long before `p15-t89` and `p15-t84`, which write most destinations,
  so the check is T91's, and it confirms every destination in R1's table before the release.

## 3. Rules — What the project's copy says

### R1 — The snippet keeps what the project owns, says it in words, and loses every block the server can say

WHEN the shipped snippet is rewritten THE SYSTEM SHALL hold exactly the blocks marked Stays below and
none of the blocks marked Moves or Retired, and each Stays block holds its required tokens, the words a
test looks for so that a block cannot be dropped or reworded away unnoticed. The config block
(`arkeology:config`) keeps its own markers outside the snippet.

| Block of today's snippet | Disposition | Where the content lives afterwards | Written by | Required tokens |
|---|---|---|---|---|
| Opening line, and the never-write instruction (reads `local_only_types` and `local_only_paths` from the config block) | Stays | the snippet | this task | `arkeology:config`, `local_only_types`, `local_only_paths` (AC-28) |
| ADR variants A and B | Stays, reworded to name no tool or parameter | the snippet, the one variant `adr_strategy` selects | this task | the labels `Variant A` and `Variant B` |
| When to write | Stays as one sentence: persist what a session produces that a later session will want | the snippet | this task | `later session` |
| Artifact type table | Retired | `arkeology://schema/types` (already lists all sixteen types with usage and tier) | exists | none |
| Description quality | Moves | the `description` entry of `arkeology://schema/artifact` | `p15-t89` (Hand-offs) | none |
| Tier selection | Retired | `arkeology://schema/tiers` and `arkeology://schema/types` (already carry it) | exists | none |
| Query strategy | Retired | `arkeology://schema/query-strategy` | exists; `p15-t89` R12 amends it | none |
| Synthesis workflow | Retired | `arkeology://schema/query-strategy`, its write-back renamed | `p15-t84` `resources.py` row | none |
| Referencing other artifacts: the URI form | Moves | the `sources` and `content` entries of `arkeology://schema/artifact` | `p15-t89` (Hand-offs) | none |
| Referencing other artifacts: reference healing | Stays as one sentence: when a reference no longer resolves, look for the intended target and propose the fix to the operator, never rewrite it silently | the snippet | this task | `no longer resolves` |
| Pointer to MCP Resources | Stays as one sentence that says the server publishes its schema, tiers, types, visibility rules and query strategy as resources under `arkeology://schema/` | the snippet | this task | `arkeology://schema/` |
| Post-commit protocol | Behaviour stays (R4); mechanics move (R5) | the snippet; the query-strategy resource and the two tool descriptions | this task; `p15-t84` | R4's tokens |
| Pipeline reconcile and recovery (`p9-t31a` R26 and R28; not in the shipped snippet) | Stays (R3) | the snippet | this task | R3's tokens |

**Example**

- Given the rewritten snippet, then it contains no markdown table and none of the headings "Artifact
  type selection", "Description quality", "Tier selection", "Query strategy" or "Synthesis workflow".
- Given a project whose config block says `adr_strategy: git-only`, then the snippet written for it
  holds Variant A and not Variant B, and neither names a tool or parameter.
- Given a rewrite that drops the never-write instruction, or rewords it so it no longer reads
  `local_only_types` and `local_only_paths` from the config block, then the drift test fails (AC-28).

**Why:** the copy is the one text the server cannot update, so it holds only what changes with the
project's policy and not with the server's surface. Alternatives rejected:

- Keep the snippet whole and rely on the refresh: every release that touches a name offers every
  project a refresh, and the copy is wrong in between.
- Retire the snippet and put everything in the server instructions: the never-write instruction and
  the ADR policy are the project's own choices, which the config block in `AGENTS.md` records and the
  server cannot know, and a host that drops the instructions (R6) would then carry nothing.

Source: B-18; NFR-12; AC-28; `p9-t31a` R21 (its content list is replaced by this table)

### R2 — The snippet names no tool, parameter or response field, except in the pipeline subsection

WHEN the snippet is shipped THE SYSTEM SHALL name, as a code span, no registered tool, no parameter of
a registered tool and no response field, outside the pipeline subsection (R3). The pipeline subsection
names the tool `reconcile_index` and no other tool; the response fields and variables it names are
those R3 lists. A name is matched the way `p15-t89`'s Testing Approach matches names: a name matches a
backtick code span that contains it with a non-identifier character, or the span's edge, on both
sides, so `id` does not match inside `artifact_id`. The registered tools and their parameters are read
from the server, never listed in the test.

**Example**

- Given the snippet, then no code span outside the pipeline subsection equals a tool name such as
  `search_artifacts` or a parameter name such as `since_ulid`, `commit_sha` or `tier`.
- Given a later task that adds a tool parameter, then the snippet's test needs no edit and still holds.

**Why:** a name in the copy is a promise the server cannot keep once it renames it, and a project's
copy cannot be corrected without an operator's yes. The pipeline subsection is the exception because
its reader acts without the server's help and the names are the actions (R3).

Source: B-18; AC-80

### R3 — The pipeline subsection tells an agent in a CI/CD job to reconcile before the job ends and to keep unresolved entries out of the log

WHEN the snippet is shipped THE SYSTEM SHALL hold, outside both ADR variants, a subsection with the
behaviour `p9-t31a` R26 and R28 state, in the snippet's own words and without their Why paragraphs, and
resting only on what the write tools return today (`error: partial_write`), never on `failure_logged`,
which no write tool returns yet (R12, B-25):

- A call that returned `partial_write` makes the agent call `reconcile_index` before the job ends; the
  job fails, quoting the response, when that call returns an error (`credential_error` or any other) or
  when an artifact the calls named is still in `failed` or `stuck_failures`.
- Before a job fails for that reason, the agent writes every failure-log line of the artifacts the
  calls named to `arkeology-recovery.jsonl` in the job's working directory — never to the job's log
  output, never staged or committed. The snippet tells the team that owns the pipeline to set
  `FAILURE_LOG_PATH` in the server's environment to a path in the job's working directory, so that the
  agent knows where the failure log is, and names no default location.
- The snippet tells the team that owns the pipeline to keep that file as a restricted job artifact
  whenever the job fails, and states the recovery: with every server that uses the target log stopped,
  append the kept entries to the failure log of a server configured with the same artifact bucket and
  write prefix, then run `reconcile_index` from that server.

**Example**

- Given a pipeline agent whose update returned `partial_write` and whose end-of-job `reconcile_index`
  returned `credential_error`, then the job has failed, `arkeology-recovery.jsonl` holds that
  artifact's failure-log line, and the log output does not.

**Required tokens (R10 item 5):** `partial_write`, `reconcile_index`, `failed`, `stuck_failures`,
`credential_error`, `FAILURE_LOG_PATH` and `arkeology-recovery.jsonl`; and the subsection does not hold
`failure_logged`.

**Why:** the reader is a headless agent whose host is the least likely to read a resource (R6), and a
failure here is unrecoverable: the failure log sits on a host discarded when the job ends, with the
only copy of a failed write's links. It stays in the snippet because losing it costs data, while
losing any other block costs a turn. The rule uses only what ships. `p3-t15` R11's `failure_logged`
flag and R7's per-user default location are not built, and this task does not build them (R12); a
rule that branched on the flag or named the default would send the agent to a field and a path the
server does not have. Telling the pipeline to set the log location itself holds either way. When a later
task builds the flag, the rule can use it at the price of one revision bump (R8).

Source: NFR-11; `p9-t31a` R26, R28; `p3-t15` R4, R9, R10 (R7 and R11 are recorded as not built in R12)

### R4 — The snippet tells the agent, in words, how commits and artifacts are linked

**Hard to reverse:** a commit link is only ever added, so an artifact linked to the wrong commit stays
linked to it and drops out of every later proposal.

WHEN the snippet is shipped THE SYSTEM SHALL tell the agent, without naming a tool, a parameter or a
field, and with the required token of each step (R1):

1. Keep a list of the artifacts this session created or updated, one or many at a time, and has not yet
   linked to a commit (`not yet linked`). An artifact a migration wrote is never on it: linking migrated
   artifacts is the migration skill's own choice.
2. After every commit (`after every commit`): when the list is empty, make no Arkeology call and say
   nothing. Otherwise show the operator the listed artifacts with the commit, which they may confirm,
   trim or add to, and link the confirmed ones to that commit. The artifacts linked leave the list. One
   the operator took off stays on the list for the next commit, unless the operator says it belongs to
   no commit, which removes it for good. When linking fails, tell the operator and keep the list; when
   it stopped part-way, the artifacts the response says were already linked leave the list, and the
   rest are linked once the cause is resolved.
3. When the session no longer holds the list, ask Arkeology to propose the unlinked artifacts, starting
   from the point the session's last proposal reached when the session remembers one. When the session
   remembers none, first ask the operator whether to propose from the beginning
   (`whether to propose from the beginning`), saying that the answer can be long when the namespace holds a migration or teammates' unlinked work, and ask Arkeology only
   on the operator's yes. When the operator asks which artifacts were never linked (`never linked`), ask
   for the proposal from the beginning at once, without that question and whatever the session
   remembers. Show each proposed artifact with its title, type and last-edit time, and link only those
   the operator confirms. A proposal covers the whole namespace, so it lists teammates' unlinked work
   too.
4. Never link an artifact to a commit without the operator's confirmation (`confirm`).

The snippet has no session-start step: the agent never generates a timestamp or runs code outside the
server to obtain one.

**Example**

- Given a session that wrote two artifacts and then commits, when the operator confirms both, then
  both are linked to that commit and the session's list is empty.
- Given a commit made while the list is empty, then the agent makes no Arkeology call and says nothing.
- Given a teammate's unlinked artifact in the same namespace, when this session commits, then it is
  neither shown nor linked: it is not on the session's list.
- Given a session that migrated forty documents and then commits, then none of them is shown or linked:
  a migration's writes are not on the list.
- Given an artifact the operator says belongs to no commit, then it leaves the list and is not shown at
  the next commit.
- Given a link of three artifacts that stopped after the first, then the first leaves the list and the
  other two are linked again once the cause is resolved.
- Given a session that lost its list and holds no earlier proposal, then the agent asks the operator
  whether to propose from the beginning before it asks Arkeology for anything, and asks nothing of
  Arkeology on a no.
- Given the same session, when the operator asks which artifacts were never linked, then the agent asks
  for the proposal from the beginning at once, with no question first.

**Why:** the behaviour is unchanged from `p9-t31a` R35 and its reasons stand (a proposal is keyed on
namespace and write time and cannot tell teammates' work from this session's; the session's own write
responses already name what it wrote). What changes is who owns the mechanics: the tool names, the
parameters and the cursor are the server's to change, so they leave the copy (R5). A migration's writes
stay off the list because a list that only a link can empty would offer all of them again at every later
commit once the operator chose not to backfill them, and the operator cannot take a link back; the
operator chose this on 2026-12-17, with the exit for an artifact that belongs to no commit. The question
before a proposal from the beginning exists because that proposal has no cap (the `propose_commit_links`
contract) and covers the whole namespace, including a migration's unlinked documents and teammates' work;
the operator chose it on 2026-12-22. Cost: one question on a path that is rare, and a refused question
leaves the unlinked artifacts findable by the explicit request.

Source: FR-31; FR-53; `p9-t31a` R35 (replaced by R4 and R5); the migration skill's Step 5 commit-link
choice; adr-2026-06-16-artifact-commit-traceability

## 4. Rules — What the server says, and what no rule may assume

### R5 — The commit-link section of `arkeology://schema/query-strategy` states the mechanics: the list, the tools, the cursor and when to adopt it

WHEN `query_strategy_content` is written THE SYSTEM SHALL carry one commit-link section, replacing
today's section on `propose_commit_links` and `link_metadata`, which holds a third, older variant of
the protocol (a proposal bounded by the first write, a `commit_sha`, a `references` backfill). The
section states, in this order:

1. **The list.** The `artifact_id` of every create or update success response, and of every bulk
   create or update result entry that reports `written: true`; an entry carrying an `error` adds
   nothing, and a `migrate_artifacts` result adds nothing (R4 item 1).
2. **The link.** After a commit: `git rev-parse HEAD` for the SHA, then, on the operator's
   confirmation, `add_artifact_links(artifact_ids=[<confirmed ids>], commit_refs=[<sha>])`. A
   response without an `error` removes the confirmed ids from the list. With an `error`, the caller
   keeps the SHA and the ids not yet linked and repeats the call once the cause is resolved. A stopping
   error names the failing `artifact_id` and lists the `linked_ids` already done (`p15-t84` R21): those
   leave the list and are not sent again, and the call is repeated for the rest. An error that lists
   none leaves the list as it was, and the merge de-duplicates a repeat.
3. **The fallback.** For a list the session no longer holds, `propose_commit_links(since_ulid=<cursor>)`,
   which proposes links and writes none (the section does not name `commit_sha` here, `p15-t89`; the
   refusal of a call that passes one is the tool's own, `p15-t84` R39). The bound is the cursor the caller holds; a caller that holds
   no cursor asks the operator before it sends a call without `since_ulid` (R4 item 3), because that call
   proposes every unlinked artifact in the namespace and can be long. When the operator asks which
   artifacts were never linked, the call carries no `since_ulid` whatever cursor the caller holds, and no
   question comes first, because only an unbounded proposal reaches the entries the operator left out
   earlier (item 5).
4. **The cursor.** The response is `{"proposed": [...], "next_since_ulid": str}`, the cursor minted
   before the scan (`p15-t84` R40). The caller keeps it in its session context, since the server keeps
   none, and adopts it as its next `since_ulid` once the link call for what it confirmed returns no
   `error`, keeping the previous cursor when it fails so the same proposal can be asked again. The link
   response carries no cursor (`p15-t84` R41).
5. **A partial confirmation.** When the operator confirms only some of the proposed entries, the caller
   still adopts the cursor after the link call returns no `error`. When the proposal was empty, or the
   operator confirmed none, it adopts the cursor at once, because no link call follows. An entry the
   operator left out falls below the cursor and is found again only by a proposal with no `since_ulid`,
   which the caller makes when the operator asks which artifacts were never linked (item 3). A held-back
   artifact the session itself wrote stays on the session's list (step 2 of R4) and is unaffected.

The ordinary path (items 1 and 2) is also in the descriptions of the two tools it calls, so an agent
that reads no resource still has it: the description of `add_artifact_links` says that it adds the
commit references to the named artifacts and never removes one, and the description of
`propose_commit_links` says that it takes only `since_ulid`, returns `proposed` and `next_since_ulid`,
and that `next_since_ulid` is passed back as `since_ulid` once the link succeeded.

**Example**

- Given a proposal that returned artifacts A and B with cursor K, when the operator confirms A only and
  the link call returns no `error`, then the caller's next proposal uses K, and B appears in it only if
  it was written at or after K.
- Given the same session, when the operator later asks which artifacts were never linked, then the call
  carries no `since_ulid`, and B is proposed.
- Given an empty proposal with cursor K, then the caller adopts K without any link call.
- Given a link of three ids that returns `annotation_unavailable` after linking the first, then the
  caller keeps its previous cursor, removes the first id from its list, and repeats the call with the
  other two ids and the same SHA once the operator has resolved the cause.
- Given a caller that holds no cursor, then it asks the operator before it sends a `propose_commit_links`
  call without `since_ulid`, and it sends none on a no.

**Why (A partial confirmation still moves the cursor; decided by the operator on 2026-12-16, who chose this over keeping the old cursor):** the alternative, keeping the old cursor until
every proposed entry is linked, makes the same left-out entries reappear at every commit for the rest
of the session, which trains the operator to confirm them. The operator's omission is an answer; the
entries stay findable by an unbounded proposal on request, and the session's own artifacts, the ones an
operator most often holds back for a later commit, stay on the list. Cost: a teammate's artifact the
operator left out is not proposed again unless asked for.

**Why (The first-write bound is dropped):** the older variant bounded the fallback by the last-edit
identifier of the session's first write. A bulk create or update returns no such identifier per entry,
so a session whose first write was a bulk one had no bound to use, and `requirements.md` (FR-31) allows
only the bound an earlier proposal returned. The cursor is that bound, and a proposal with no bound
costs nothing the cursor would have saved except a longer list for the operator to read.

**Why (The text lives in the resource and the descriptions, not the snippet):** it names three tools,
five parameters and the cursor, all of which this phase changes. The text is `p15-t84`'s to write
(Hand-offs); this rule fixes what it says, so the two specs do not each state the protocol.

Source: FR-31; FR-53; `p15-t84` R21, R39, R40, R41 and its Hand-offs on the snippet-slimming task;
`p9-t31a` R35

### R6 — No rule depends on an agent having read a resource at the start of a session

WHEN a behaviour must happen without the agent being asked THE SYSTEM SHALL state it in the snippet or
in the server instructions (R7), never only in a resource. A resource serves the agent that goes
looking, from the snippet's pointer, from the instructions or from an error message. A rule an agent
needs at the moment it calls a tool is also in that tool's description, which reaches the agent
whenever it can call the tool.

Evidence, from each vendor's documentation as read on 2026-12-16:

| Host | Resources | Server instructions |
|---|---|---|
| MCP specification 2025-06-18 | "Application-driven": the host decides how to incorporate them; nothing obliges a client to read one | An optional field of the initialize result; use by a client is not required |
| Claude Code | Read on an explicit `@` mention or through built-in tools the agent may choose to call; a mention stays plain text in a headless `claude -p` run; reading can be denied | Loaded at session start, cut at 4,096 characters (2,048 before version 2.1.296) |
| opencode | Read through built-in list and read tools the agent chooses to call | Added to the system prompt, omitted when every tool of the server is denied |
| Codex | No unprompted read stated | Read at initialization and used as server-wide guidance; the first 512 characters should stand alone |
| VS Code with Copilot Chat | The user attaches them by hand; they are not shown to the agent automatically | Not stated |
| Copilot CLI, Claude Desktop | Not checked | Not checked |

**Example**

- Given a host that never reads a resource, when an agent has written an artifact and the operator then
  commits, then it still offers to link what it wrote, because the trigger is in the snippet and in the
  instructions, and the tool's description tells it how to make the call.

**Why:** B-18's first question is whether an agent reliably reads a resource at session start in every
host. No documentation says it does, and one host documents that it does not. Alternatives rejected:

- A snippet line "read these resources first": a second behaviour the agent may skip, and a read at the
  start of every session, including those that never touch Arkeology.
- A resource-only protocol: the host that never reads one then has no protocol at all.

Source: B-18; FR-18; `p4-t18` (resources as a pull channel)

### R7 — The server sends one static instructions string when a client connects; it states when to use Arkeology and where the guidance is, and names no tool

WHEN a client connects THE SYSTEM SHALL return, in the initialize result's instructions field, one
string with these properties:

- **Triggers first.** Its first 512 characters stand alone and state the three triggers: search before
  work earlier sessions may have covered; write what a session produces that a later session will
  want; after a commit, offer to link what the session wrote to it, only with the operator's
  confirmation. It also says that the project's `AGENTS.md` records what must never be written. The
  test looks in those 512 characters for the phrases `search before`, `later session` and
  `confirmation`, and for `AGENTS.md`, so a string that merely mentions searching and commits fails.
- **Pointers.** It then points to the `arkeology://schema/` resources for the fields, the types, the
  tiers, the visibility rules and, for searching, linking and synthesising, the query strategy.
- **No tool, parameter or field name** as a code span, under the same matcher as R2, and no step of the
  commit protocol, which is R5's.
- **At most 1,024 characters**: the first 512 hold the triggers and the rest the pointers. The bound is
  the size the statement needs and not a host limit; Claude Code cuts instructions at 4,096 characters
  (2,048 before version 2.1.296), so the string fits both.
- **Every `arkeology://` URI it names is registered** by the server, except the prefix
  `arkeology://schema/`, which names the group of five schema resources, as R10 exempts
  `arkeology://artifact/{id}` for the snippet.
- **Static.** It holds nothing taken from the environment, the project or the session, so it carries no
  configuration and no secret, and it is the same for every project.

A project that never ran setup receives the same string, which is the only guidance it gets (FR-18).

**Example**

- Given a real client connecting to the server, then the initialize result's instructions equal the
  string, its first 512 characters contain the three triggers, and it is at most 1,024 characters.

**Why:** B-18 framed two options, a snippet and a resource. A third channel exists, is documented as
delivered by Claude Code, opencode and Codex, and does not depend on the agent choosing to read. Cost:
up to 1,024 characters of every session's context in those hosts, and a second statement of the three
triggers to keep in step with the snippet, which is why they are three sentences and a test holds them.
It is the one addition beyond B-18's frame; striking it leaves R1 to R6 and R8 to R13 intact. The server
sets no instructions today.

Source: B-18; FR-18; AC-92; the Claude Code, opencode and Codex documentation in the sources

## 5. Rules — The marker, the refresh and the drift guard

### R8 — The snippet's markers carry a snippet revision, an integer that moves only when the snippet's text does

**Hard to reverse once a release carries it:** every project set up afterwards holds the marker in its
own `AGENTS.md`, outside this repository, and every skill that finds, compares or replaces the snippet
must then recognise it.

WHEN the snippet is shipped THE SYSTEM SHALL hold `<!-- arkeology:snippet <revision> -->` as its first
line and `<!-- /arkeology:snippet -->` as its last, each on its own line, inside the shipped file's
outer code fence. The revision is a positive integer, 1 in the first release that carries the markers.
A change to any text between the markers, either ADR variant included, raises it by one in the same
change; a release that leaves the text alone leaves the revision alone. When setup writes the snippet
to the project's `AGENTS.md` it copies both markers unchanged, so the copy says which revision it came
from. This amends `p9-t31a` R36: the spelling of the markers is unchanged, the stamp is no longer the
release version, and the snippet file is no longer one of the files a release updates.

**Example**

- Given the snippet shipped at revision 1, then a project's `AGENTS.md` holds
  `<!-- arkeology:snippet 1 -->` on the line before the snippet and `<!-- /arkeology:snippet -->` after
  it, with the config block outside both.
- Given a release that changes server code only, then the shipped opening marker still reads
  `<!-- arkeology:snippet 1 -->` and no project is offered a refresh.

**Why:** a release-version stamp would offer every project a refresh at every release, though after
this task most releases leave the text alone, and the second cost `p9-t31a` R36 accepted, a changed
snippet held under the previous release's stamp, goes too. A revision names a text a person can find in
the file's history. Alternatives rejected: a content hash, which no person can read or compare; and no
marker, which leaves replace-in-place to the heading heuristic the unmarked clause of `p9-t31a` R20
needs only once.

Source: FR-24; `p9-t31a` R36; B-18

### R9 — A skill that finds a project's snippet out of date offers a refresh and replaces it only on the operator's yes, except that a re-run of setup replaces it in place; a copy with no markers counts as out of date

WHEN a skill compares a project's snippet with the shipped one THE SYSTEM SHALL apply `p9-t31a` R37's
procedure with the revision as the stamp:

| The project's snippet | The skill |
|---|---|
| Revision equal to the shipped one | Says in one line that it is current, and changes nothing |
| Revision higher than the shipped one | Says in one line that the installed skills are older than the project's copy and should be synced, offers no replacement, and changes nothing |
| Revision lower than the shipped one, or no markers | Names both revisions, or says the project's has none; says replacing discards any edit made between the markers; replaces in place only on the operator's yes (with the variant `adr_strategy` selects), and on no leaves `AGENTS.md` unchanged. A re-run of setup is the exception: it replaces in place without asking, as `p9-t31a` R20 states, because the operator asked for the re-run |
| Absent from `AGENTS.md`, or no `AGENTS.md` | Says nothing about it, and changes nothing |

The three places that compare keep their rules otherwise: `p9-t31a` R20 (re-running setup replaces the
snippet in place, an unmarked copy by its headings; a copy at a higher revision is left unchanged, as
the table's second row says, and setup still updates the config block and the scope-exclusion
decisions), `p9-t31b` R4 (the migration skill checks, at the
step that holds its AGENTS.md check, which is Step 6 in the shipped skill) and `p9-t34` R8 (the sync
skill checks after the update action, and in OpenCode before the cache clear).

The sync that installs this release runs the previous release's sync skill, which has no snippet check,
and a Claude Code skill's new text applies only after `/reload-plugins`; so that sync offers no refresh,
and the first run of the sync or migration skill afterwards does, while a re-run of setup replaces the copy in place (T91's hand-off says so).

**Example**

- Given a project set up from release 0.7.1, whose copy has no markers, when the sync or the migration
  skill of this release runs, then it says the project's snippet has no revision and offers the refresh;
  on no, `AGENTS.md` is byte for byte unchanged. When the operator re-runs setup instead, the unmarked
  copy is replaced in place with no question.
- Given a project at revision 1 and a shipped snippet at revision 1, then no question is asked.
- Given a project at revision 2, committed by a teammate, and skills that ship revision 1, then the skill
  says the installed skills are older and should be synced, and asks nothing about replacing the text.
- Given the same project, when the operator re-runs setup with skills that ship revision 1, then the
  config block and the scope-exclusion decisions are updated, the snippet stays at revision 2, and setup
  says in one line that the installed skills are older and should be synced.

**Why:** B-18's second question, answered: the refresh survives because policy text changes too and
the copy is the one text the server cannot reach, and it is cheaper now, because revisions move rarely.
Every installed copy is unmarked, so the unmarked path runs once for every project at this release;
what it costs the operator is one yes per project. A higher revision is not out of date: a teammate's
refresh committed to the shared `AGENTS.md` makes a machine whose skills are not yet synced the older
side, and offering to replace the newer text would commit a downgrade that the teammate's next run then
offers to undo. A re-run of setup is the one place that would otherwise replace a copy without asking,
so it follows the table too for a higher revision (the operator decided this on 2026-12-22); for a lower
revision or no markers it keeps `p9-t31a` R20's replacement in place, because the operator asked for the
re-run. FR-24 says so: a copy that records a later revision than the guidance the skill ships is left
unchanged.

Source: FR-24; FR-45; FR-23; `p9-t31a` R20, R37; `p9-t31b` R4; `p9-t34` R8

### R10 — A drift test pins the revision to the text, keeps names out of the snippet and keeps the required content in it; the snippet is not a release version file

WHEN the unit suite runs THE SYSTEM SHALL check the shipped snippet in five ways:

1. **Revision against text.** The test holds one pair, the revision and the SHA-256 of the text between
   the markers with line endings normalised, both variants in place. It fails when the text changed and
   the pair did not, saying to raise the revision and update the pair, and when the marker's revision
   differs from the pair's. It catches a forgotten bump; a pair edited without a bump stands out in the
   diff.
2. **Name budget.** R2.
3. **Registered URIs.** Every `arkeology://` URI the snippet names as a code span is one the server
   registers, or the `arkeology://artifact/{id}` form, or the prefix `arkeology://schema/`.
4. **Retired content absent.** R1's "no table, no retired heading", and none of the session-start step
   R4 retires: no code that generates a timestamp, no `commit_sha`, no `since_ulid`.
5. **Required content present.** The required tokens of every Stays block in R1's table, of R3 and of
   each step of R4, so that the never-write instruction (AC-28) and the confirmation step cannot be
   dropped while every other check stays green.

The snippet is not a version file: no release step writes into it, and `AGENTS.md` names no version file
for it. This retires `p9-t31a`'s `test_snippet_stamp_drift.py` row, which asserted the marker equalled
`pyproject.toml`'s version, and its row making the snippet a version file beside `pyproject.toml`
and `package.json`.

**Example**

- Given an edit to a sentence of the snippet with no change to the pair, then the test fails and says
  to raise the revision.
- Given a release that bumps `pyproject.toml` and `package.json` only, then no snippet test fails.
- Given a rewrite that drops the word `confirm` from R4's last step, then check 5 fails.

**Why:** the revision is only worth having if it is honest, and a convention nobody checks is the one
that rots; the test costs one file and no release step. The two old T31 validation files were the only
place that looked for the never-write keys, and they check a path that no longer exists, so check 5
takes their place (Resolved Question 5).

Source: FR-24; AC-28; `p9-t31a` R36 (amended); B-20's snippet rows

## 6. Rules — The sync pre-approval

### R11 — The installer writes no pre-approval for the sync pull, because Claude Code does not match one

`p9-t33c` R5 has `install.sh` pre-approve `Bash(git -C ~/.claude/plugins/marketplaces/arkeology pull)`,
character for character the command the sync skill runs in Claude Code (`p9-t34` R2). Its premise was
that Claude Code matches a Bash rule against the command text before the `~` is expanded. Claude Code's
documentation does not say how a `~` in a Bash rule behaves, so the operator checked it on 2026-12-16
(Resolved Question 4), on Claude Code 2.1.348 in manual permission mode. A harmless stand-in command was
used, because the operator's global wildcard rule for `git -C * pull` hides the real command, and the
matching is the same for both. The results:

| Rule | Command typed | Observed |
|---|---|---|
| written with `~` | the same text, with `~` | a permission prompt |
| written with the full home path | the same command, with `~` | a permission prompt |
| none covers it (control) | any | a permission prompt |

The first row ends the premise: the rule never matches. The second row shows that writing the rule with
the full home path does not help while the command is written with `~`, and the skill's command would
then need the full path as well, a machine-specific string the agent must reproduce byte for byte.

WHEN this task is implemented THE SYSTEM SHALL meet R11 as follows. This amends `p9-t33c` R5 and
`p9-t34` R2, and the operator chose it on 2026-12-16:

1. `install.sh` writes no pre-approval rule for the sync pull.
2. It still removes the exact entry `Bash(git -C * pull)`, and only that one, that earlier versions of
   the script wrote, and prints that it did, as `p9-t33c` R5 states.
3. It prints one line that says the sync skill asks Claude Code's permission for its pull each time.
4. The sync skill's Claude Code block keeps its command written as `p9-t34` R2 states it, with the `~`
   unexpanded, and says that Claude Code will ask permission for it. The operator approves it once per
   sync.

**Example**

- Given `~/.claude/settings.json` holding `Bash(git -C * pull)` and no other `git` rule, when `install.sh`
  runs, then the entry is gone, no `git -C` rule has been added, and the script printed the removal and
  the line about the permission prompt.
- Given a Claude Code session in manual permission mode, when the operator invokes
  `/arkeology:sync-arkeology-plugin`, then Claude Code asks permission for the pull once, and the skill
  then runs `/reload-plugins`.

**Why:** a pre-approval that never matches costs nothing but is a rule the next reader will believe
works, and the only form that could match, with the full path on both sides, is machine-specific and
would need its own manual check. A sync is infrequent, and one prompt per sync is the cheaper price.
Alternative rejected by the operator: a rule with the home path expanded at install time, with the sync
skill running the pull by the clone's absolute path.

Source: FR-35 (withdrawn by this rule, see Hand-offs); AC-47; `p9-t33c` R5; `p9-t34` R2; B-20 (the
installer's check row); the operator's check of 2026-12-16

## 7. Rules — Stable rules built as written

### R12 — Rules the stable Phase 9 specs state and the files do not yet meet are built as those specs state them

WHEN this task is implemented THE SYSTEM SHALL meet each rule below as its spec states it, with the
amendments R8, R9 and R13 make. Each row was checked against the file as it stands.

| Item | Governing rule | The file today |
|---|---|---|
| Migration skill checks the snippet's revision | `p9-t31b` R4, with R9 | The AGENTS.md check, Step 6 "AGENTS.md update", checks presence only. The rule's step number is out of date: T40 added a step before it |
| Setup skill: restart between the client entry and the health check | `p9-t31a` R33, with R13's step numbers | The restart text says "one restart picks up both changes"; there is no VS Code with Copilot Chat row, and no wait after a declined write |
| Setup skill: resume | `p9-t31a` R34, with R13's step numbers | No resume offer exists |
| Setup skill: absolute path | `p9-t31a` R32 | The skill says to resolve the absolute path but neither names it to the operator beside the entry nor gives an example path beside the reference table |
| Setup skill: index mode | `p9-t31a` R27 | Step 2 has no `indexMode` check and does not stop with the `update-index-mode` command. No other task owns it |
| Setup skill: the already-configured branch | `p9-t31a` R20, R34, with R13's step numbers | Step 4's permission gate sends an operator whose client file already holds the entry on to "the smoke test (Step 5)"; Step 5 is the AGENTS.md configuration and the health check is Step 6, so the text reads "AGENTS.md configuration (Step 5)" |
| Sync skill: Copilot | `p9-t34` R3 | Says only `./install.sh`, with no `git -C <clone> pull` first |
| Sync skill: OpenCode | `p9-t34` R1, R8 | Gives the `rm -rf` and no snippet check before it |
| Sync skill: the check after the update | `p9-t34` R8, with R9 | No check exists on Claude Code or Copilot |
| Sync skill: restart wording | `p9-t34` R7 | The Notes end with "restart the Arkeology server process"; the rule says restart the MCP client |
| Sync skill: the server is not updated | `p9-t34` R7, new text | The Notes say the skill updates the plugin and skills only, and not the Arkeology server. They add that this release's skills need this release's server, so both are updated together: against an older server the migration skill's descriptors carry no text and the live call fails every entry |
| Installer: the rule and its printed lines | `p9-t33c` R5, as amended by R11 | Writes the wildcard `Bash(git -C * pull)` and prints only "added" or "already present"; R11 has it write no pre-approval and print the permission line |
| Installer: remove the old wildcard | `p9-t33c` R5 | Not in the script |
| Installer: confirm the plugin installed | `p9-t33c` R4, R9 | No `claude plugin list` check; the session-refresh section prints the HTTPS form unconditionally, where R9 allows it only after a failed check |
| Validator: missing skills directory | `p9-t33d` R6 | `scripts/validate.py` exits 0 for a missing directory and for one with no `SKILL.md`; the rule says exit 1 naming the directory |

Two rules of `p3-t15` are recorded here as **not built, and not built by this task**, because R3 first
relied on them and no code or task meets them: R11 (every response that promises a failure-log entry
says whether it was written — no write tool and no archive response returns `failure_logged`; a
partial-write response carries only `error`, `message` and `artifact_id`) and R7 (the failure log
lives at one fixed per-user location for each artifact bucket — `Settings.FAILURE_LOG_PATH` defaults
to `.arkeology_failures.jsonl`, relative to the server's working directory). R3 depends on neither.
B-25 tracks them.

The sync skill's Claude Code block already runs `git -C ~/.claude/plugins/marketplaces/arkeology pull`
and then `/reload-plugins`, which is `p9-t34` R2, and the installer already runs
`claude plugin marketplace update arkeology`, which is `p9-t33c` R4's second call; neither is a row.

**Example**

- Given `plugins/arkeology/skills/` missing, when `scripts/validate.py` runs, then it exits 1 saying no
  `SKILL.md` was found under that directory.

Source: B-20; B-25; `p9-t31a` R20, R27, R32, R33, R34; `p9-t31b` R4; `p9-t33c` R4, R5, R9; `p9-t33d` R6;
`p9-t34` R1, R3, R7, R8; `p3-t15` R7, R11 (not built)

### R13 — The setup skill keeps its shipped step order: AGENTS.md at Step 5, the restart and health check at Step 6

WHEN `p9-t31a` is amended THE SYSTEM SHALL read, for the setup skill: Step 5 writes the config block and
the snippet to `AGENTS.md`; the operator then restarts the client from the project root; Step 6 is the
health check and, when it passes, the end. `p9-t31a`'s R1, R16, R19, R21, R33, R34 and its Boundaries say
the reverse (the health check at Step 5, AGENTS.md at Step 6, the restart before Step 5) and are amended
to match. R33's restart table and wait, and R34's resume, are built as stated with the resume point at
Step 6. Step 4's already-configured branch, which today sends the operator to "the smoke
test (Step 5)", reads "AGENTS.md configuration (Step 5)" (R12).

**Example**

- Given an operator who completes Step 5 and restarts the client from the project root, then one
  restart has loaded the server entry and the new `AGENTS.md`, and the resumed run starts at Step 6.

**Why:** a client reads its instructions file when a session starts. `p9-t31a`'s order writes `AGENTS.md`
after the restart, so the agent would see the snippet only after a second one; the shipped order was
chosen to avoid that, and `p9-t31a` flags it. Cost: a server that fails its health check has already
had `AGENTS.md` written, which re-running Step 6 after the fix does not undo and does no harm. This is
Resolved Question 1.

Source: `p9-t31a` R1, R16, R19, R21, R33, R34 and its note on the Step 5 and Step 6 order

## 8. Boundaries

**Always:**
- The snippet names no tool, parameter or response field outside the pipeline subsection (R2).
- A change to the text between the markers raises the revision in the same change (R8, R10).
- The server instructions are static, hold no environment, project or session content, and name every
  URI they point to as a registered one (R7).
- No release ships with a block missing from the snippet whose destination in R1's table has not
  landed; T91's release check confirms each one (§ 2).
- The pipeline subsection names only what the write tools return today (R3).

**Ask First:**
- Changing the marker's spelling after a release carries it (R8).
- Adding a schema resource URI to carry a retired block: `p15-t89` asks first, and R1 needs none.
- Moving the pipeline subsection out of the snippet (R3).
- Reordering the setup skill's steps the other way (R13).

**Never:**
- A second statement of the commit protocol's mechanics in the snippet. Revisit if a host is shown not to
  deliver tool descriptions to the agent.
- An instruction to read a resource first (R6). Revisit if a host documents that its agent reads
  resources at session start.
- A compatibility note for a removed name in the snippet; AC-80's rejection names the replacement.
  Revisit if AC-80 is withdrawn.
- A rule in the snippet that branches on `failure_logged` or names a default location of the failure
  log, until the task that builds `p3-t15` R7 and R11 lands (R3, B-25).
- A release version as the stamp, or the snippet as a version file. Revisit if the snippet's text starts
  changing with every release.
- A fallback that reads the annotation store a second way, or any degraded mode, to make a skill work
  where the deployment is unsupported (AGENTS.md "Never add fallback paths"). Revisit only with a
  decision recorded in an ADR.

## 9. For the developer agent

### Files to Touch

Contract first, then each test file before the implementation file it gates.

| File | Action | What |
|---|---|---|
| `docs/contracts/modules/arkeology.resources.md` | Modify (first, by the contract author through `writing-contracts`) | The symbol that returns the server instructions string and its guarantees from R7 |
| `tests/unit/test_agents_snippet_drift.py` | Create (before the snippet) | R10's five checks; the required tokens of R1, R3 and R4 (AC-28 among them); R4's absences. Fails against the shipped snippet, which has no markers and names tools |
| `plugins/arkeology/skills/setting-up-arkeology/references/agents-snippet.md` | Modify (rewrite) | R1 to R4 and R8; its opening note still says "Step 6" and "Part A" for the step that is Step 5 |
| `tests/unit/test_resources.py` | Modify (before `resources.py`) | R7's string: length, the trigger phrases and `AGENTS.md` within 512 characters, no name, every URI registered or the `arkeology://schema/` prefix |
| `tests/unit/test_server.py` | Modify (before `server.py`) | R7 through a real `fastmcp.Client(_app)`: the initialize result carries the string |
| `src/arkeology/resources.py` | Modify | The function that returns R7's string. Does not touch `query_strategy_content` or the schema texts, which are `p15-t84`'s and `p15-t89`'s |
| `src/arkeology/server.py` | Modify | Pass that string to the `FastMCP` constructor in `_app` |
| `plugins/arkeology/skills/setting-up-arkeology/SKILL.md` | Modify (after the task that removes the fourth annotation operation) | R9 and R13; R12's setup rows, Step 4's "smoke test (Step 5)" included; Step 5 copies both markers unchanged |
| `plugins/arkeology/skills/migrating-to-arkeology/SKILL.md` | Modify (before T88) | R9 at the Step 6 "AGENTS.md update" check; the old snippet's tool names there are T88's and T91's |
| `plugins/arkeology/skills/sync-arkeology-plugin/SKILL.md` | Modify | R12's sync rows with R9, the Notes saying that this release's skills need this release's server; the Claude Code block says Claude Code asks permission for the pull (R11) |
| `install.sh` | Modify | R12's installer rows; R11 |
| `tests/unit/test_validate_script.py` | Create (before `scripts/validate.py`); *uncertain* | `p9-t33d` R6: run a copy of `validate.py` placed in a temporary `scripts/` with no `plugins/` beside it, once with no directory and once with a directory holding no `SKILL.md`; no test of `scripts/` exists today |
| `scripts/validate.py` | Modify | `p9-t33d` R6 |
| `tests/skill_validation/validate_t31.sh`, `tests/skill_validation/checklist_t31.md` | Delete (after `test_agents_snippet_drift.py` passes) | Neither is wired into a CI job or hook; the script points at a `skills/` directory that no longer exists, and only the checklist names a block R1 retires (the synthesis guidance). The drift test's required tokens (R10 item 5) take over the checks that stay. Nothing else references them. The operator chose deletion on 2026-12-17 |

Not touched: `AGENTS.md` (no version-file row is added); `CHANGELOG.md`, `README.md` and
`SERVER-REFERENCE.md` (T91); the stable specs and the requirements (Hand-offs).

### Contracts

- `docs/contracts/modules/arkeology.resources.md` governs `register_resources` and its five schema
  resources and gains R7's symbol, written before the tests. A contract outranks this spec where they
  differ.
- `docs/contracts/modules/arkeology.tools.propose_commit_links.md` and
  `arkeology.tools.link_metadata.md` govern the response shapes R5 quotes; `p15-t84` rewrites them, and
  R5 states only the caller's behaviour, never a shape beyond what `p15-t84` R40 and R41 state.
- No data contract changes. The snippet and the skills have none.

### Testing Approach

TDD for the server and the drift test; manual smoke tests for the skills and `install.sh`, as the
Phase 9 specs state (no TDD for non-server files). No file in the mutation `only_mutate` scope is
touched, so no mutation run is needed.

1. Contract amendment for `arkeology.resources` first.
2. `tests/unit/test_agents_snippet_drift.py` → the snippet rewrite. Confirm it fails first.
   - R10 item 1: the revision and hash pair; fails on a text change with the pair untouched, and when
     the marker disagrees with the pair.
   - R2 and R10 item 2: the registered tools and their input schemas are read through a real
     `fastmcp.Client(_app)` listing; no code span outside the pipeline subsection matches a tool or
     parameter name under the name matcher of `p15-t89`'s Testing Approach; inside the subsection the only
     tool is `reconcile_index`.
   - R3: the subsection holds `partial_write`, `reconcile_index`, `failed`, `stuck_failures`,
     `credential_error`, `FAILURE_LOG_PATH` and `arkeology-recovery.jsonl`, and does not hold
     `failure_logged`.
   - R10 items 3 and 4, and R1's absences and the two ADR variants' labels.
   - R10 item 5, presence: the required tokens of R1's Stays blocks, including `arkeology:config`,
     `local_only_types` and `local_only_paths` for the never-write instruction (AC-28), and R4's
     `not yet linked`, `after every commit`, `whether to propose from the beginning`, `never linked` and
     `confirm`. Confirm that dropping each one fails the test.
3. `tests/unit/test_resources.py` → `resources.py`: R7's length, the phrases `search before`,
   `later session` and `confirmation` and `AGENTS.md` in the first 512 characters, no name, every named
   URI registered or the `arkeology://schema/` prefix.
4. `tests/unit/test_server.py` → `server.py`: the initialize result a real client holds carries the string.
5. `tests/unit/test_validate_script.py` → `scripts/validate.py` (uncertain, see Files).
6. Skills and `install.sh`, manual, by the governing specs' own smoke items: `p9-t31a` Testing Approach
   for R27, R32, R33 and R34, the refresh of an unmarked copy and a re-run of setup over a copy at a higher revision (R9); `p9-t31b` for R4; `p9-t34` items 1, 3, 6
   and 7; `p9-t33c` items 3a, 5 and 7; `p9-t33d` item 11. R11 replaces item 8 of `p9-t33c`.
7. R11, manual: after `./install.sh`, `~/.claude/settings.json` holds no `git -C` rule, and
   `/arkeology:sync-arkeology-plugin` in manual permission mode asks permission once for the pull (AC-47).
   The two T31 validation files no longer exist, and a search of the repository finds no reference to
   them.
8. The gates of AGENTS.md: unit suite, `ruff check`, `ruff format --check`, `mypy src/`,
   `uv run arkeology`, `npm test`.

### Hand-offs

Stable specs and requirements are not edited by this task's developer; the PM or architect revises them
with the operator's approval.

| To | Hand-off |
|---|---|
| The PM, before dispatch | Requirement rows (through `writing-requirements`, with the operator's confirmation): FR-24 (a copy is marked with the snippet revision it was taken from), FR-45 (the check names both revisions), NFR-12 (the snippet's content is R1's Stays rows; the rest is in the resources), FR-35 (withdrawn) and AC-47 (one prompt per sync, by R11) are done. The operator confirmed on 2026-12-17, and the architect applies in `requirements.md` in the same pass: FR-23 and AC-21 (compare the revision of the guidance, "an earlier revision" or none, as FR-24 and FR-45 do), FR-24 (the guidance is written before the health check), NFR-12 (the pipeline rules may name the one repair call and the result fields they act on; no file or key names), FR-18 (one sentence for the static server instructions), and the clean-up of NFR-12, FR-31, FR-35 and AC-47. The operator confirmed on 2026-12-22, and the architect applied: FR-24 (a copy that records a later revision than the guidance the skill ships is left unchanged), FR-18 (the bound of 1,024 characters on the statement) and the new row AC-92, which verifies FR-18. FR-35's pointer names `p15-t95-snippet-slimming` R11 until `p9-t33c` is amended. Resolved Questions 1 to 7 record the rulings, and no question is open. The plan's task 95 trace adds FR-18, FR-23 and AC-21; its Done adds AC-28, AC-47 and AC-92 and reads that every installed copy "is offered the refresh at its first run of the sync or migration skill of this release", and is replaced in place at a re-run of setup. When the task lands, delete backlog row B-18 and the B-20 rows it carried, and remove cross-references to them, per AGENTS.md; B-25 stays until the failure-log rules are built |
| `p15-t84` (blocking: this spec is accepted first) | Its `resources.py` row writes R5's commit-link section, replacing the third variant of the protocol, and renames the synthesis write-back; the same row drops the first-write bound from the `last_edited_ulid` entry of the artifact schema text ("use as `since_ulid` in `propose_commit_links`"), which R5 item 3 retires. Its `server.py` docstring rows write the two sentences R5 gives the tool descriptions; its tests add: the section names no `commit_sha` on `propose_commit_links`, no cursor from the link call, `add_artifact_links` and the partial-confirmation rule. T84 keeps the server's half of the protocol (no `commit_sha`, the cursor minted before the scan, no cursor from the link call) and points to R5 for the caller's half: adoption, partial confirmation, what leaves the list after a stopping error. Its Hand-offs bullets on the snippet-slimming task are answered by R4 and R5 |
| `p15-t89` | R7's `description` row carries the guidance the snippet loses: the field is the primary search signal; at most 280 characters, present tense, concrete; name the outcome, the technology and any named constraint; one bad and one good example. Its `content` entry carries one sentence: link an artifact the content mentions by its `arkeology://artifact/` URI, not a file path. A test token for each. T89 states all of this in its R7 rows and its token table. |
| `p9-t31a` | R20 and R37 say revision for stamp, and R20 leaves a copy at a higher revision unchanged (R9); R21's content list is replaced by R1's table; R26 and R28 point to R3 as their home, which states them without `failure_logged`; R35 is replaced by R4 and R5; R36 says revision (R8); R1, R16, R19, R33, R34 and Boundaries take R13's order; Step 4's "smoke test (Step 5)" becomes "AGENTS.md configuration (Step 5)"; the Files rows for the markers and stamp, `test_snippet_stamp_drift.py` and the version-file row are replaced by R10; the Testing Approach checklist lines on stamp equality go |
| `p9-t31b` | R4 says revision for stamp and names the step that holds the check |
| `p9-t34` | R8 says revision for stamp; the example's release numbers become revisions; Testing Approach item 7 says the same |
| `p9-t33c` R5, `p9-t34` R2 | Amended by R11, pending: no pre-approval is written, the printed line says the pull asks permission, and the Claude Code block says Claude Code will ask |
| `p9-t33d` | None; R12 builds R6 |
| The architect | `adr-2026-06-16-artifact-commit-traceability` gets a "Revision — 2026-12-17", and `overview.md`'s ADR-009 row a matching note: the proposal's cursor, minted before the scan and adopted after a successful link, replaces the first-write bound; the bound is applied in process, not as an index filter; the protocol's behaviour is in the snippet and its mechanics in the query-strategy resource and the tool descriptions; owners `p15-t84` R39 to R41 and `p15-t95` R4 and R5. Recorded in the ADR's Revision — 2026-12-17 |
| The backlog | B-25 records `p3-t15` R7 (the per-user failure-log location) and R11 (`failure_logged` on create, bulk and archive responses) as not built (R12). Created by the architect pass of 2026-12-17; deleted when a task builds them, and the pipeline rules (R3) may then use them at the price of a revision bump |
| The contract author | The `arkeology.resources` symbol (R7) before the tests |
| T88 | Follows this task; its migration `SKILL.md` rows describe the skill after R12's baseline and R9, and its Step 5 text gains one sentence, "the migration's writes are not on the session's commit list" (R4), with a text check in its step 3 |
| T91 | `CHANGELOG.md`: the snippet is now policy only, every installed copy is offered a refresh once, by the sync or migration skill, because none has markers, and the server sends instructions. The sync that installs this release runs the previous release's sync skill, which has no snippet check, so `CHANGELOG.md` and the README's upgrade step tell the operator to run the sync skill once more, to be offered the refresh, or to re-run setup, which replaces the copy in place. This release's skills need this release's server, and the sync skill updates skills only, so both are updated together. The setup and migration documentation follows R1. Before the release, confirm every destination in R1's table has landed |

## 10. Open Questions

None. Items 1 to 4 were decided or observed on 2026-12-16, items 5 to 7 were decided on 2026-12-17 and
items 8 to 10 on 2026-12-22; all are recorded below.

## Resolved Questions

1. **Setup skill step order (R13): decided by the operator on 2026-12-16.** Keep the shipped order,
   AGENTS.md at Step 5 and the restart and health check at Step 6, so one restart loads both; `p9-t31a`
   is amended to match (R12).
2. **Delivery of the server instructions (R7): decided by the operator on 2026-12-16.** Keep R7. Delivery
   on VS Code with Copilot Chat, Copilot CLI and Claude Desktop stays unverified, and no rule depends on
   it, since the snippet carries the triggers (R6). A host found not to deliver them is recorded in the
   documentation, and nothing else changes.

3. **A partial confirmation (R5): decided by the operator on 2026-12-16.** The caller adopts the cursor
   after any successful link, so an entry the operator left out is not proposed again unless asked for.

4. **The `~` check (R11): run by the operator on 2026-12-16, outcome B.** Claude Code 2.1.348, manual
   permission mode, with a stand-in command (`touch`), because the operator's global wildcard rule for
   `git -C * pull` hides the real sync command until the installer removes it. A rule written with `~`
   did not match the same command written with `~`: Claude Code prompted. The control, a command no rule
   covers, prompted too, so the test is valid. A rule written with the full home path did not match the
   command written with `~` either, so Claude Code does not expand `~` before matching. The choice
   between the two ways out was the operator's, on 2026-12-16: no pre-approval, one prompt per sync
   (R11). The alternative, a rule with the home path expanded at install time and the sync skill running
   the pull by the absolute path, was rejected.

5. **The two old T31 validation files (R10, Files): decided by the operator on 2026-12-17.** Delete
   `tests/skill_validation/validate_t31.sh` and `checklist_t31.md` in this task. The script checks a
   `skills/` path that no longer exists, neither file is wired to CI or a hook, and the drift test's
   required tokens (R10 item 5) check what remains of them.
6. **The pipeline rules (R3): decided by the operator on 2026-12-17.** Reword them to what the write tools
   return today (`partial_write`, `error`), rather than build `failure_logged` and the per-user log
   location in Phase 15. That the pipeline then sets its own `FAILURE_LOG_PATH` is the architect's
   consequence of that ruling, since no default location is named. B-25 records the unbuilt rules.
7. **A migration's writes and the commit list (R4): decided by the operator on 2026-12-17.** A migration's
   writes are never on the session's list, and an artifact the operator says belongs to no commit leaves
   the list for good.
8. **A re-run of setup and a newer snippet (R9): decided by the operator on 2026-12-22.** Setup follows
   the revision table for a copy at a higher revision: it leaves the snippet unchanged, says that the
   installed skills are older and should be synced, and still updates the config block. For a lower
   revision or no markers it keeps its replacement in place. FR-24 gained the clause.
9. **A lost list and no cursor (R4, R5): decided by the operator on 2026-12-22.** The agent asks the
   operator whether to propose from the beginning before it asks Arkeology, and the operator's explicit
   request for what was never linked stays unbounded and unasked.
10. **The length of the server instructions (R7): decided by the operator on 2026-12-22.** At most 1,024
    characters, not 2,048. The earlier figure was the lower of Claude Code's two documented limits, which
    caps the string without saying what it needs; a draft of the three triggers and the pointers came to
    about 630 characters. The same figure is in FR-18 and AC-92.
