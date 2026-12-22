---
type: Plan
id: backlog
title: Backlog
description: All work waiting to be started for Arkeology — deferred improvements, issues, and not-yet-built features organised by topic with stable IDs.
tags: []
okf_version: "0.2"
sources:
  - resource: .docs/reviews/architecture-review-2026-11-10-arkeology.md
    title: Architecture review — Arkeology (whole design record)
    last_modified: 2026-11-10T11:21:17Z
  - resource: docs/specs/p3-t15-partial-write-failure-log.md
    title: T15 — Partial Write Failure Log
    last_modified: 2026-11-10T16:24:49Z
  - resource: .docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md
    title: Architecture review — Arkeology, plan phases 9, 10 and 12
    last_modified: 2026-11-15T16:30:41Z
  - resource: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html
    title: Amazon S3 User Guide — Hybrid search with Amazon S3 Vectors
  - resource: https://aws.amazon.com/about-aws/whats-new/2026/11/s3-vectors-hybrid-search/
    title: Amazon S3 Vectors now supports hybrid search (What's New, 16 November 2026)
  - resource: https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-vectors-raises-filterable-metadata-40kb-per-vector/
    title: Amazon S3 Vectors raises the filterable metadata limit to 40 KB per vector (What's New, 20 November 2026)
  - resource: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html
    title: Amazon S3 User Guide — S3 Vectors limitations and restrictions
  - resource: https://github.com/open-knowledge-format/open-knowledge-format
    title: Open Knowledge Format — the current repository of the specification (v0.3); the earlier GoogleCloudPlatform/open-knowledge-format is deprecated
  - resource: .docs/reviews/architecture-review-2026-12-15-arkeology-namespace-changes.md
    title: "Architecture review — Arkeology, design-record changes of 2026-12-15 (namespace decision and follow-ons, reduced scope)"
    last_modified: 2026-12-15T13:36:15Z
  - resource: .docs/reviews/architecture-review-2026-12-16-arkeology-phase15-gate-amendments.md
    title: "Architecture review — Phase 15 gate amendments of 2026-12-16"
    last_modified: 2026-12-16T16:23:48Z
generated:
  by: "axians-pm/claude-sonnet-4.6"
  at: 2026-06-13T18:25:19Z
revised:
  by: "axians-architect/claude-sonnet-5-5"
  at: 2026-12-22T12:18:33Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "human:mlnrt"
    at: 2026-12-15T14:56:37Z
  - by: "axians-architect/claude-opus-5-5"
    at: 2026-12-16T09:42:06Z
  - by: "axians-architect/claude-sonnet-5-5"
    at: 2026-12-17T09:34:01Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T11:57:32Z
---

# Backlog

The single home for all work **waiting to be started** — issues, deferred improvements, and
not-yet-built features. Tasks are pulled from here into the current open phase in
[`plan.md`](plan.md) when we decide to tackle them; there is no pre-planned schedule.

Organised by topic. Each item keeps a stable ID so brainstorming docs, specs, and reviews can
reference it:
- **`B-…`** — deferred backlog items (features, improvements, or design-first items that
  require brainstorming before they can be specced).
  When a `B-` item is completed, delete its entire row from `docs/planning-artifacts/backlog.md`
  and remove all cross-references to it in specs, ADRs, and `plan.md`.

Items that were promoted to a phase are **not** listed here — see the phase history in
[`plan.md`](plan.md).

---

## Retrieval quality

- **B-1 — Retrieval-quality benchmark harness.** Reusable harness measuring recall/precision of
  Arkeology semantic search vs OKF-style `index.md` progressive-disclosure navigation over a fixed
  corpus at N≈10/100/1000 artifacts; repeatable as corpus and embedding model evolve. Substantiates
  the "semantic memory beats progressive-disclosure wiki at scale" positioning claim.
  Source: [`brainstorming-2026-06-15-okf-alignment.md`](../brainstorming/brainstorming-2026-06-15-okf-alignment.md) (OQ1).

- **B-6 — Recency-weighted search ranking.** Blend an age signal into
  `search_artifacts` ranking so a fresher artifact is not tied by pure cosine similarity with a
  superseded older one. The temporal data already exists (`last_edited_ulid` on every vector — no
  re-index needed) and the ranking choke point is single (`_search_helper.py` `run_search_loop`
  final sort, shared by search + synthesise). **Design-first — requires an ADR before spec** for
  three non-trivial decisions: (1) **tier/type-aware decay** — tier-3 canonical ADRs are *meant* to
  age slowly while tier-2 session notes should decay fast, so a blanket penalty is likely wrong;
  (2) **score combination** — cosine scores are in [−1, 1], so a naive multiplicative decay
  misbehaves on negative scores and needs normalization; (3) **default-on vs opt-in per query**,
  and the caveat that post-hoc reranking only reorders the fetched candidate pool, not the whole
  index. This item is the *ranking* half of the recency work; the *transparency* half — surface
  the artifact's age on each result and let the agent discount stale hits itself, with ranking
  left untouched — shipped separately, see
  [`p12-t54-search-age-transparency.md`](../specs/p12-t54-search-age-transparency.md).

- **B-21 — Evaluate hybrid (vector + full-text) search for `search_artifacts`.** S3 Vectors can fuse
  a BM25 full-text ranking over configured text fields with the vector ranking in one `QueryVectors`
  call (Reciprocal Rank Fusion), on `ENHANCED` indexes only. The searchable text is written into
  vector metadata, in a field named in the index's text-search configuration (at most 10 fields of
  at most 100 KB each). A field can be added to an existing index and AWS backfills it in the
  background (minutes to hours; queries on a field still building are rejected; a field's analyzer
  cannot be changed, only removed and added again). **Parked for evidence, not for design:** the
  design record holds no case of a search missing an exact identifier, while the vision names search
  quality as the top value risk and "semantic search is the right retrieval mechanism" as an
  assumption.
  - *Experiment — this item's first and only deliverable, with no production change.* Load a
    representative corpus (a real team's artifacts) into a scratch index in a new vector bucket,
    with `title` and `description` configured as full-text fields. Replay about 30 real agent
    queries, a mix of identifier-style and conceptual ones, as vector-only, full-text-only and
    hybrid queries, and record for each whether the artifact the agent actually needed is in the top
    10, plus latency. The operator sets the adoption threshold before the run. Keep the instrument
    beside the other calibration tests. Record the price of full-text and hybrid queries too: it was
    not verified when this row was written.
  - *If the experiment shows a gain — an ADR before any spec decides:*
    - **What feeds the text field.** (A) `title` + `description` (+ tags), already in vector
      metadata: added by configuration and backfill, with no re-embedding, no rewrite and no change
      to the content rule. (B) Section bodies: finds body-only identifiers, but breaks the rule that
      artifact content lives only in S3, grows storage and write cost (AWS bills on vector plus
      metadata bytes), returns the text with every hit (`returnMetadata` is all-or-nothing as far as
      the documentation shows), and widens `requirements.md` C-04's all-or-nothing exposure from
      titles, descriptions and tags to bodies, because an index is one IAM resource where S3 access
      can be scoped per prefix; it needs an explicit operator ruling on the rule and on C-04.
      (C) Extracted identifiers only: the stated use case without prose, at the cost of a new
      extractor in the write path. Start from (A).
    - **Required, never "when configured".** The no-fallback rule applies: one startup check
      (check 5 extended: the configured fields exist and are active) and a breaking release, ideally
      the one that already carries the `ENHANCED` Admin step.
    - **The search contract.** `arkeology.tools.search` documents `score` as cosine similarity in
      [−1, 1]; hybrid ranks by a rank-fused score, and AWS documents a vector distance only for hits
      that matched on the vector side, so the loop's missing-distance signal for index corruption
      needs redefining. FR-03 ("ranking by semantic relevance only") is a final requirement and
      changes through the requirements process.
    - **The SDK.** The locked `boto3` (1.45.1, raised for the index mode) declares `queryTexts` on
      `QueryVectors` and an `UpdateMetadataConfiguration` operation. Whether it declares every field
      the full-text configuration and the hybrid query need has not been checked, so check it before
      the experiment.
    - **Testing.** moto implements neither BM25 nor rank fusion, and a fake would test itself, so
      hybrid correctness is integration-only against real AWS, plus a unit test of the request and
      response shape.
    - **Duplicate lexical hits.** Every vector of an artifact carries the same `title` and
      `description`, so one artifact can fill several lexical ranks; the collapse-by-artifact loop
      absorbs it but spends fetch budget.

  *When promoted.* When the operator wants search-quality evidence, or when an agent session shows a
  missed exact-identifier lookup.
  Source: [Hybrid search with Amazon S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-hybrid-search.html);
  [What's New, 2026-11-16](https://aws.amazon.com/about-aws/whats-new/2026/11/s3-vectors-hybrid-search/);
  `vision.md` Product-Value-Failure Pre-Mortem; architecture discussion of 2026-11-29.

## Cross-scope security

- **B-5 — Hard cross-scope security boundary.** Today the tier/visibility gate is a soft
  control: S3 Vectors authorization is all-or-nothing per index, so every team sharing the
  vector index can technically read all teams' vector metadata (titles, descriptions, tags)
  and embeddings, including tier 2 — cross-scope deployment is a mutual-trust topology
  (documented 2026-07-02 in ADR-007 revision, the requirements.md Constraints table, and the
  SERVER-REFERENCE Cross-Scope Security Model). Two candidate solutions, design-first
  (brainstorming + ADR before spec):
  1. **Hosted MCP server** — deploy Arkeology as a shared service (requires the HTTP
     transport, NFR-05): the server holds the AWS credentials, clients authenticate to it,
     and the tier/visibility gate runs on the trusted side of the boundary. Turns the
     existing gate into a real access control without index topology changes.
  2. **Split vector index** — each team owns a private vector index; tier 3 `shared`
     vectors are additionally replicated into a shared discovery index. Index-level IAM
     (resource tags / separate ARNs) then provides a true hard boundary. Costs: dual
     writes on tier 3 shared artifacts, a cross-index reconcile story, and a search path
     that queries two indexes.
  Source: [`adr-2026-05-29-tier-based-access-control.md`](../architecture-decisions/adr-2026-05-29-tier-based-access-control.md)
  (Revision 2026-07-02).

## OKF interoperability

- **B-2 — OKF export adapter (+ governance).** `arkeology export --okf <scope>` emitting an OKF
  bundle (git repo + `index.md` + `log.md` + cross-links) on a **best-effort** basis: preserve
  each document's existing agent-authored frontmatter, fill gaps from Arkeology's stored metadata
  (`tags`; OKF `timestamp` ← `last_edited_ulid`; Arkeology `date` → custom key; add `resource`),
  and append Arkeology's extra tags. Arkeology does **not** transform non-OKF content into OKF
  (the authoring agent's job) and makes no internal schema change; vector index stays
  OKF-agnostic. Must reuse the scope/tier/visibility gate at export time, exclude/partition
  `hidden`/cross-scope artifacts, and stamp the bundle as ungoverned downstream. Open detail:
  precedence when existing frontmatter and Arkeology metadata disagree (default: existing
  frontmatter authoritative, Arkeology fills gaps only). Also resolves the
  visual-reading-interface export path.
  Source: [`brainstorming-2026-06-15-okf-alignment.md`](../brainstorming/brainstorming-2026-06-15-okf-alignment.md) (D1, D2a, D4).

- **B-13 — Freshness check for every document that carries sources.** Under OKF's reader-side
  model (D20), any document with `sources` — a spec citing its brainstorming session, not only a
  synthesis — can be checked by following each source edge forward: report a source missing,
  archived, or stale against its captured `last_modified`. Undecided whether this surfaces on
  read, in a widened scheduled audit, or not at all; `check_synthesis_freshness` stays
  synthesis-only regardless. Needs a decision before it can be specced.
  Source: [`brainstorming-2026-09-17-okf-v02-adoption.md`](../brainstorming/brainstorming-2026-09-17-okf-v02-adoption.md) (D20).

- **B-14 — "Unverified since revised" flag in listings and search results.** FR-71 surfaces the
  advisory flag (D41) on `read_artifact` only, where it is free: the read already loads the
  `verified` annotation and `revised` from object metadata. Showing it in `list_artifacts` and
  `search_artifacts` too is deferred here. *Approach chosen (PM session with operator,
  2026-09-24):* a **`last_verified: {by, at}`** key in **vector metadata only**, derived from the
  entry with the latest `at` in the `verified` annotation (entries may be backdated, so not
  simply the last appended) — the `commit_refs` pattern: the annotation stays the
  sole source of truth (D44), the vector copy is a derived projection that `reconcile_index`
  rebuilds from it and that is never read back as truth. Recording a verification then becomes
  annotation append → vector metadata update, the same two-store path and failure-log repair
  `link_metadata` already uses.
  - *Why not the other options.* Per-artifact reads of the `verified` annotation: annotations
    are one GET each, so a listing would go from two to three GETs per artifact per page, and
    search — which reads no annotations today — would gain one per result. `last_verified` in
    **object** metadata, mirroring `revised`: unlike `revised`, which only moves on a content
    write that re-PUTs the object anyway, a verification is not a content write and S3 object
    metadata cannot be edited in place, so every verification would need an archive-style
    re-PUT that first reads and then re-applies the link, revision-history and `verified`
    annotations the re-PUT wipes — the heaviest write path, for a small append.
  - *Constraints.* A new vector-metadata key is filterable by default, so it counts against the
    filterable budget on every section vector (40 KB on the `ENHANCED` index the server requires,
    2 KB on `CLASSIC`; one `{by, at}` is ~70 bytes); non-filterable
    slots are fixed at index creation, so making it non-filterable would need a re-index.
    `last_verified` is a house key, not OKF — the schema resource (FR-18) must say it is the
    latest entry of `verified`. D35's objection to deriving `revised` from the history annotation
    does not apply: `verified` has no durable home other than its annotation.
  - *When promoted.* Recording a verification is `add_artifact_verification`, separate from
    `add_artifact_links` (D46). Adding the vector update makes it duplicate `add_artifact_links`'
    vector-write-and-failure-log path — extract that into a shared helper at that point rather
    than copying it. Migration of existing verifications is moot (none exist before this phase).
  Source: [`brainstorming-2026-09-17-okf-v02-adoption.md`](../brainstorming/brainstorming-2026-09-17-okf-v02-adoption.md) (D41, D44).

- **B-4 — OKF import of foreign bundles.** Ingest an external OKF bundle into an Arkeology scope:
  the `migrating-to-arkeology` skill accepts an OKF bundle as an input source, and/or an
  `import_okf` tool that reads each concept, stores its content, and embeds it. Map OKF free-form
  `type` onto Arkeology's enum with a fallback for unmapped types (OKF consumers must not reject
  unknown types). In scope per the first-class OKF commitment (D6).
  Source: [`brainstorming-2026-06-15-okf-alignment.md`](../brainstorming/brainstorming-2026-06-15-okf-alignment.md) (D6).

- **B-16 — Match an artifact `type` regardless of case and punctuation.** Types are stored
  verbatim and matched exactly (T77 R3), so `attested computation` does not find
  `Attested Computation` — in Studio's "Other type…" box (T77 R6) or in any `type` filter of the
  tools. brainstorming-2026-09-17-okf-v02-adoption D37 rejected case-insensitive matching because
  S3 Vectors filters compare exactly, so it needs a second, normalised copy of `type`. *Idea to
  evaluate first:* store beside `type` a normalised copy — letters and digits only, lower-cased —
  in filterable vector metadata, and apply the same conversion to the `type` argument on the
  server before filtering, so `Attested Computation`, `attested-computation` and
  `attested_computation` all find it. The stored `type` stays verbatim and is what readers see.
  *To settle before it can be specced:* the new key counts against the filterable metadata budget
  on every section vector; existing vectors need it added (a store-migration step or a reconcile
  pass); two types differing only in case or punctuation (`Spec` and `spec`) would share one
  filter group, as T77 R7 already makes them share one id slug — intended? And whether a better
  option exists, for example a Studio dropdown built from the types actually in use. Needs a
  decision before it can be specced.
  Source: brainstorming-2026-09-17-okf-v02-adoption D37; T77 R6 (Operator, 2026-11-15).

- **B-24 — Adopt OKF v0.3.** The project stays on OKF v0.2 (the OKF v0.2 Adoption ADR,
  `adr-2026-09-25-okf-v02-adoption.md`, `### 11`), and the specification's repository has moved:
  `GoogleCloudPlatform/open-knowledge-format` is deprecated, and OKF is now at
  `open-knowledge-format/open-knowledge-format`, which has a v0.3. Adopting it means making the
  changes the ADR records as decided now and adapted later:
  - *Timestamps.* A date alone is a valid timestamp in v0.3, the start of that day in UTC. Accept it
    in T79's strict parser, in T84 R7's check of `sources[].last_modified`, and in the migration's
    pre-write stop on a link target that declares one (T88 R3).
  - *Paths.* A path with no leading `/` resolves from the directory of its file, with a bundle-root
    fallback for older bundles. Change the migration's source resolution to match (T88 R12), which
    today reads every path but `./` and `../` ones from the repository root.
  - *Own keys.* v0.3 asks a producer to name its own keys `x-<producer>-<name>`, and `relationships`,
    `revised`, `id` and a relationship's `namespace` are keys it does not define. Decide whether any
    is renamed; only a field's name could move, never its storage.
  - *Verification currency.* v0.3 counts a verification only when its time is equal to or later than
    `generated.at`, which it defines as the last meaningful change, where Arkeology's `generated.at`
    is first authorship. Decide which of Arkeology's two times plays that role, then make the
    "unverified since revised" signal (T83) follow it.
  - *Typed relationships* stay deferred upstream, so `relationships` stays a house key and nothing
    changes.
  - *Read v0.3 in full first.* The list above is what was decided to record. v0.3 also changes the
    lifecycle keys (a `superseded_by` path, and an unknown `status` value read as not `stable`,
    which T81 rejects at write), so it is not an inventory.

  Needs a decision before it can be specced: when to adopt, and each choice above. The adoption gets
  its own ADR, as the v0.2 ADR says a later version does.
  Source: the OKF v0.2 Adoption ADR `### 11` (Operator, 2026-12-15); the architecture review of
  2026-12-15, listed in this document's `sources`.

## Artifact formats

- **B-23 — Handle artifact formats other than markdown, in general and not only in migration
  (design-first).** The design assumes an artifact is text that can be read, embedded and rendered as
  markdown, and nothing says what happens to another format, an image for example. Today these places
  assume the extension is `.md`: a bare `arkeology://artifact/<id>` link expands to
  `{namespace}/{id}.md` at write (T84 R37); a relationship's `to` is a bare id whose target key is
  taken as `{namespace}/{to}.md` (T84 R12); and T87 R5's note on extensions says a key with another
  extension is named only by its full key, in a source, because no bare id or relationship reaches
  it. The migration skill (T88) writes every file that declares an `id` as `.md`, whatever its own
  markdown extension, and leaves other formats out. *To settle before it can be specced:*
  **storage and retrieval**: how a non-text object is stored and what `read_artifact` and the
  resource return for it (the bytes, a link, a derived text); **what is embedded**: nothing, or a
  caption or extracted text, produced by what and at what cost; **how Studio shows it**: a viewer, a
  placeholder or nothing; and **how a link names it**: whether a relationship's `to` or a bare id
  can carry an extension, which would reopen T84 R12 and T87 R5. Needs a decision before it can be
  specced.
  Source: `docs/specs/p15-t88-migration-frontmatter.md` R5 (Operator, 2026-12-15).

## Operational tuning

- **B-11 — Repair a `link_metadata` vector-write failure without re-embedding the artifact.** When
  `link_metadata`'s vector-metadata write fails, it records a failure-log entry, and `reconcile_index`
  replays that entry through its full re-index path — re-embedding every section of the artifact
  through Bedrock. But `link_metadata` never changed the content or the embeddings; the divergence is
  metadata-only, and `link_metadata` itself repairs exactly that shape of divergence at zero Bedrock
  cost. A transient vector blip part-way through a 100-artifact `link_metadata` call therefore costs
  100 artifacts' worth of embedding on the next reconcile, to restore data no embedding is needed for.
  The fix is a metadata-only repair path in reconcile's Phase 1, selected by the entry's
  `failure_step`, falling back to the full re-index for entries that genuinely need one. Correctness
  is unaffected either way — the current behaviour produces the right result expensively, which is why
  this is an efficiency item rather than a defect and was deliberately excluded from the task that
  fixed its sibling findings.
  Source: 2026-09-06 diff review of commits since `35b04a8`.

- **B-7 — Unify per-tool concurrency bounds under one configurable mechanism.** `write_artifacts.py`
  is the only tool whose bounded-concurrency fan-out is caller-configurable (`artifact_concurrency`,
  default 3, clamped to `[1, 15]`). The Phase 12 T63 codebase-hygiene pass converted four more tools'
  sequential per-artifact loops to the same bounded-concurrency pattern
  (`purge.py`, `freshness.py`, `link_metadata.py`, `reconcile.py`) but each hardcodes its own fixed
  bound (`5`, matching `SECTION_CONCURRENCY`'s default) with no caller or operator override —
  reviewed and accepted as non-blocking for T63 itself, but the inconsistency is worth resolving.
  Two more instances hardcode the same bound of `5`: `list.py`'s `_fetch_link_fields` (the
  per-artifact link-field read) and, mirroring it, `propose_commit_links.py` (T58). With
  `include_links` off by default (T10 R11) the default listing makes none of those reads, so the
  `list.py` instance only matters for a caller that asks for the link fields. Include both in the
  unification.
  Propose a single, simple mechanism instead of independent bounds — e.g. one shared setting/
  constant, or extending `artifact_concurrency`-style per-call override to every tool that fans out — design-first:
  decide whether this should be a global server setting (env var, one source of truth, no per-call
  tuning) or a per-call parameter matching `write_artifacts.py`'s existing shape.
  Source: Phase 12 T63 review (2026-08-19).

- **B-8 — Two residual hand-rolled duplicates of patterns T68 just centralized, outside T68's own scope.**
  Phase 12 T68's review surfaced these while confirming the extractions of the error-code helper and of the last-edit-time deriver were complete — both
  predate T68 and are genuinely outside the findings' originally-cited scope, not something T68 missed:
  (1) `_error_code(exc)` (in `credentials.py`) has two more hand-rolled copies of the identical
  `exc.response.get("Error", {}).get("Code", "")` idiom outside the client layer — `write.py`'s
  `_delete_orphan_vectors_with_retry` (landed with T67) and `startup.py`'s credential check — now
  importable and reusable now that `_error_code` lives in `credentials.py`. (2) `derive_last_edited_at`
  (in `_search_helper.py`) has a third near-identical copy in `resources.py`'s markdown-resource
  `last_edited_at` deriver, with a slightly different warning message — that extraction's originally-cited scope
  was only `search.py`/`propose_commit_links.py`. Low priority; fold into a future hygiene batch.
  Source: Phase 12 T68 review (2026-08-19).

- **B-17 — Let a migration descriptor name a repository file instead of carrying its text
  (design-first).** The migration skill reads every file and places its whole text in the
  descriptor's `content`, twice per document: once in the dry run, once in the write. The 2026-11-15
  specs trim the dry-run echo (T30 R16: the response returns the index and the description, not the
  document), but the write call still has the model compose every document into the tool call, and
  what is stored is whatever it emitted — no rule compares the submitted `content` with the file, so a
  dropped paragraph or a "tidied" table becomes the migrated artifact silently. *Idea:* a descriptor
  names a repository-relative file that the server reads, and keeps inline `content` for a caller with
  no file; the path form holds only while the server runs beside the files (stdio, on the developer's
  machine). *To settle before it can be specced:* **path confinement** — the server would read files
  named by the caller, and a prompt-injected document could name any readable file, so decide the root
  it may read under (the project directory, a configured root), how `..` and symlinks are handled, and
  where the contract states it; how the T56 content rewrite and the path-to-id map apply to text the
  server read; and whether the server returns a content hash so the skill can detect an edit between
  dry run and write. Needs an operator answer on the security question.
  **Planned 2026-12-16:** built in task 88 (`p15-t88-migration-frontmatter`, R39 to R45): confined to a
  directory the operator configures, with no content hash and no drift detection. Delete this row when
  task 88 lands.
  Source: architecture review of 2026-11-15 (`.docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md`).

- **B-18 — Slim the agent-instruction snippet that setup copies into each project's `AGENTS.md`.**
  The 2026-11-15 specs give the snippet opening and closing markers carrying the release version, a
  replace-in-place rule, and a stamp check in the sync and migration skills (T31a R36–R37, T34 R8), so
  a project's copy can be refreshed. What is not done: the copy still carries tool names and call
  shapes that change with the server (the tool-call example's parameters, the post-commit linking
  steps, the pipeline reconcile and recovery rules), so every server release that changes one leaves
  every earlier project's copy wrong until someone refreshes it. *Idea:* leave in `AGENTS.md` only
  what is the project's own (the never-write lists, the ADR variant) and what must be read before the
  server answers, and point to the server's guidance resources (`arkeology://schema/*`) for tool
  names and call shapes. *To settle:* whether an agent reliably reads a resource at session start in
  every host, and whether, once the copy is small, the stamp and refresh machinery still pays for
  itself. Phase 15 renames the tool surface and so changes every project's snippet, which is why this
  has to be decided before that release.
  **Planned 2026-12-16:** task 95 (`p15-t95-snippet-slimming`), which also carries the snippet, sync-skill,
  installer and validator items of B-20. Delete this row when task 95 lands.
  Source: architecture review of 2026-11-15 (`.docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md`).

- **B-19 — Make post-commit link discovery independent of the commit and free of gaps.** Two
  defects in how an agent finds the artifacts a commit should link. (1) `propose_commit_links` takes a
  `commit_sha` that it only echoes back (T37 R6, response shape): the agent must run `git rev-parse
  HEAD` before it may ask "what is unlinked?", although discovery returns the same result for any
  SHA. Make it optional or drop it and its echo; the caller passes the SHA to the link call. (2) The
  cursor for the next proposal, `next_since_ulid`, is minted by the link call after its loop (T49), so
  an artifact written between the proposal and the link — the same agent's session summary, or another
  of the developer's agents — is later than the cursor and is never proposed again. Return the cursor
  from `propose_commit_links`, minted before its scan, adopt it after a successful link, and have the
  link tool return none. Both change the `propose_commit_links` and `link_metadata` contracts and the
  post-commit protocol (T31a R35); the contracts are unchanged for now by ruling.
  **Planned 2026-12-16:** folded into task 84 (`p15-t84-sources-relationships`, R39 to R41). Delete this
  row when task 84 lands.
  Source: architecture review of 2026-11-15 (`.docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md`).

- **B-22 — Investigate a filterable `sources` copy to find the syntheses that cite an artifact.**
  Deleting or archiving an artifact must find the own-scope syntheses that cite it. The sources live
  only in the link annotation (`adr-2026-09-25-okf-v02-adoption.md`), so the check enumerates
  syntheses by a scan of the index and reads one annotation per own-scope synthesis (the "whole-scope
  enumerations" of `adr-2026-05-29-aws-backend-selection.md`), and `requirements.md` NFR-17 keeps
  delete and archive outside its 2-second bound until the project decides how to find those
  syntheses. The OKF adoption decision rejected a filterable projection of source targets as
  "unnecessary under the reader-side model", with a second copy and a cap against the 2 KB
  filterable budget as the costs; AWS's 40 KB limit on `ENHANCED` indexes (announced 2026-11-20)
  removes the cap argument. It does not remove the second copy, which reconcile and every write path
  would have to keep in step — the cost that retired the union read model. **Parked for
  investigation; design-first, an ADR before any spec,** and it reopens an accepted decision, so it
  needs the operator's ruling.
  - *To establish.* (1) Whether a pre-filtered `QueryVectors` on the projection returns every
    citing synthesis at artifact level. The 2026-11-12 calibration found a filtered query returns
    only part of an artifact's vectors above 10 vectors; whether at least one vector per artifact
    always survives is unmeasured. Measure it with the existing calibration instrument, on
    synthesis-shaped artifacts citing up to 100 sources. (2) Whether delete and archive could then
    drop both the scan and the annotation reads. (3) The cost of the second copy: the reconcile
    rebuild, every write path, the budget guard, and the rule when a list outgrows the index's
    per-value and per-vector limits. (4) The alternatives the backend-selection decision names:
    another key-addressable structure, or keeping the scan.

  *When promoted.* When delete or archive latency on a shared index matters, or when NFR-17's
  deferred clause is picked up.
  Source: `requirements.md` NFR-17; `adr-2026-05-29-aws-backend-selection.md` Consequences;
  `adr-2026-09-25-okf-v02-adoption.md` Alternatives Considered;
  [S3 Vectors raises the filterable metadata limit to 40 KB](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-vectors-raises-filterable-metadata-40kb-per-vector/);
  architecture discussion of 2026-11-29.

## Test isolation

- **B-15 — Unit tests write into the real failure log.** `tests/unit/conftest.py`'s settings
  helper redirects `FAILURE_LOG_PATH` to a temporary file only when a test passes `tmp_path`, so a
  test that drives a failure path without it appends to the default log. Every entry in this
  repository's root `.arkeology_failures.jsonl` — 790 on 2026-11-10, all under the unit-test write
  prefix `artifacts`, five of them from that day's run — came from unit tests. Once the default
  moves to the per-user location (T15 R7), the same tests would write into the developer's real
  per-user log for that artifact bucket, which every server that developer runs against the
  bucket reads, so this lands with or before that change. Fix direction: every unit test runs with `FAILURE_LOG_PATH` redirected to a
  per-test temporary file — for example an autouse fixture in `tests/unit/conftest.py` — and a
  test that needs a specific path still overrides it.
  Source: architecture review of 2026-11-10 (`.docs/reviews/architecture-review-2026-11-10-arkeology.md`).

## Design alignment

- **B-20 — Bring the code, skills and installer in line with the specs the 2026-11-15 architecture
  review changed.** The review's fixes edited specs, contracts, ADR revisions and requirements only;
  shipped code, skills and scripts still do what the older text said. One group per area:
  - *Server code:* `migrate_artifacts.py` — dry run returns `{index, description}` (the rewritten
    content only when the reference map is non-empty), stop honouring a descriptor's `overwrite`, an
    empty generated description is a generation failure; `link_metadata.py` — the stopping error
    carries the failing `artifact_id` and `linked_ids`; `reconcile.py` — an `error` code on every failed
    or stuck entry, the stuck-group check with `failure_log_superseded`, re-apply the link values to
    the annotation before pruning; `artifact.py` — `validate_references` rejects an element without
    `/`, remove `REFERENCE_FIELDS` (one single-field reverse lookup, with `_search_helper.py`);
    `write.py` — delete `_delete_orphan_vectors_with_retry` and its constants; `resources.py` — remove
    `_artifact_last_modified`; `list.py` and `server.py` — `include_links`, default off;
    `propose_commit_links.py` — stop putting `$gte since_ulid` in the index filter.
  - *Remove the fourth annotation operation:* `list_object_annotations` in `interfaces.py`, `s3.py`,
    the `credentials.py` message, `startup.py` `_check_annotations`, `tests/unit/conftest.py`, the
    tests and the integration test; `s3:ListObjectAnnotations` in the README and SERVER-REFERENCE.md
    IAM lists and in the setup skill's "four required IAM actions"; the two `AGENTS.md` lines that
    still say four.
  - *Skills and scripts:* `migrating-to-arkeology` (no concurrency prompt, batches of 15, no last
    completion step, no `unresolved_references`, the stamp check); the setup skill
    (restart and resume steps, absolute path, text model); `agents-snippet.md` (markers, stamp,
    rewritten post-commit protocol); the sync skill (Copilot pull before install, OpenCode check before
    clearing the cache, final snippet check); `install.sh` (print the exact `git -C … pull`
    pre-approval with `~` unexpanded — verify Claude Code matches it — remove the old wildcard
    rule, the `claude plugin list` check, name `claude plugin marketplace update arkeology`);
    `scripts/validate.py` (exit 1 on a missing skills folder).
  - *Tests:* new `test_snippet_stamp_drift.py`; `test_tools_list`, `test_server`,
    `test_data_resources` for `include_links`.
  - *Moved to T88:* the migration skill's status mapping, `schema.yaml`'s `artifact_id`, deleting
    `scripts/validate_manifest.py`, deleting `backfilling-references` with its README row, and the
    drift test dropping the backfill parameter are the first implementation step of
    `docs/specs/p15-t88-migration-frontmatter.md` (Baseline).
  - *Release process:* `agents-snippet.md` becomes a version file.
  **Planned 2026-12-16, completed 2026-12-17:** the server-code items ride with tasks 78 (`overwrite`),
  80 (`include_links`), 84 (the stopping error, `propose_commit_links`, and the `REFERENCE_FIELDS`
  removal), 85 (`_artifact_last_modified`), 88 (the dry-run shape, the empty description, the migration
  skill's concurrency text) and 92 (the orphan-cleanup retry). The reconcile items (the `error` code on
  each entry, the stuck-group check, re-applying the link values) are task 96. The
  fourth-annotation-operation group is task 94, first in Phase 15. The snippet, sync-skill, installer
  and validator items, the setup skill's restart step, resume step and absolute path, and the migration
  skill's revision check are task 95. Retired by `p15-t95-snippet-slimming` R10 and R11: the version-file
  item (the snippet is not a version file), the stamp drift test (a revision drift test replaces it) and
  the printed sync pre-approval with its Claude Code check (the installer writes none). Moot:
  `validate_references` rejecting an element without `/`, because `p15-t84-sources-relationships` R8
  gives a relationship's target no `/`. Already satisfied by the shipped files, closed 2026-12-17: the
  migration skill's lack of a last completion step and of `unresolved_references`, the setup skill's
  text model, and `install.sh` naming `claude plugin marketplace update arkeology`. Delete each group as
  its task lands, and this row when none is left.
  Source: architecture review of 2026-11-15 (`.docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md`).

- **B-25 — Build the failure-log rules `p3-t15` R7 and R11 never got.** Plan task 15 is marked done, but
  two of its rules are not in the code: the per-user default location of the failure log (R7: the code
  still defaults to a file in the server's working directory) and `failure_logged` on the responses of
  create, the bulk create tool and archive (R11: no write tool returns it today; `update_artifact`
  gets the flag from `p15-t78-create-update-split` R14, and `add_artifact_links` from
  `p15-t84-sources-relationships` R21 and R24). The pipeline rule of
  `p15-t95-snippet-slimming` R3 rests on neither, so it works as the code stands; when they are built
  the rule can branch on the flag, at the price of one snippet revision bump. Relates to B-15, which
  assumes the per-user location. *Resolve when:* the operator decides whether to build them.
  Source: architecture review of 2026-12-16 of the Phase 15 gate amendments
  (`.docs/reviews/architecture-review-2026-12-16-arkeology-phase15-gate-amendments.md`).
