---
type: Brainstorming
id: brainstorming-2026-12-02-aws-context-leverage
title: "AWS Context and Bedrock Managed Knowledge Bases — What Arkeology Could Leverage or Retire"
description: Explores which of Arkeology's self-made tooling AWS Context (generally available 2026-12-01) and the Bedrock Managed Knowledge Base beneath it could replace, and which new capabilities they would give, without losing immediate write-then-search or the cross-namespace gate.
tags: []
status: draft
okf_version: "0.2"
sources:
  - id: vision
    resource: docs/planning-artifacts/vision.md
    title: Arkeology — Persistent Artifact Memory
    last_modified: 2026-11-09T09:27:45Z
  - id: requirements
    resource: docs/planning-artifacts/requirements.md
    title: Arkeology — Requirements
    last_modified: 2026-11-15T21:11:29Z
  - id: backlog
    resource: docs/planning-artifacts/backlog.md
    title: Backlog
    last_modified: 2026-11-29T14:56:56Z
  - id: architecture-overview
    resource: docs/architecture-decisions/overview.md
    title: Arkeology — Architecture Overview
    last_modified: 2026-11-12T14:38:17Z
  - id: backend-selection
    resource: docs/architecture-decisions/adr-2026-05-29-aws-backend-selection.md
    title: AWS S3 + S3 Vectors + Bedrock as the Storage and Embedding Backend
    last_modified: 2026-11-15T19:56:23Z
  - id: tier-access-control
    resource: docs/architecture-decisions/adr-2026-05-29-tier-based-access-control.md
    title: Tier-Based Cross-Namespace Access Control Model
    last_modified: 2026-09-25T00:00:00Z
  - id: annotation-link-storage
    resource: docs/architecture-decisions/adr-2026-07-03-annotation-backed-link-storage.md
    title: Annotation-Backed Durable Storage for Mutable Link Fields (commit_refs + references)
    last_modified: 2026-11-15T19:56:23Z
  - id: artifact-store-brainstorm
    resource: docs/brainstorming/brainstorming-2026-05-27-artifact-store.md
    title: Brainstorming — amanox-artifact-store-mcp
    last_modified: 2026-05-27T00:00:00Z
  - id: context-ga
    resource: https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/
    title: AWS Context is now generally available (What's New, posted 2026-12-01)
  - id: context-product
    resource: https://aws.amazon.com/data/context/
    title: AWS Context — shared business knowledge for agents at scale (product page; the features and pricing pages sit beneath it)
  - id: context-what-is
    resource: https://docs.aws.amazon.com/context/latest/userguide/what-is-service.html
    title: What is AWS Context and how it works (user guide)
  - id: context-key-resources
    resource: https://docs.aws.amazon.com/context/latest/userguide/what-is-key-resources.html
    title: AWS Context — Key resources (user guide)
  - id: context-architecture
    resource: https://docs.aws.amazon.com/context/latest/userguide/how-it-works-architecture-flow.html
    title: AWS Context — Architecture layers and end-to-end flow (user guide)
  - id: context-mcp
    resource: https://docs.aws.amazon.com/context/latest/userguide/mcp-server.html
    title: The AWS Context MCP server (user guide)
  - id: context-feedback-loop
    resource: https://docs.aws.amazon.com/context/latest/userguide/feedback-loop.html
    title: AWS Context — Feedback loop (user guide)
  - id: context-puttrace
    resource: https://docs.aws.amazon.com/context/latest/APIReference/API_PutTrace.html
    title: AWS Context API reference — PutTrace
  - id: context-regions
    resource: https://docs.aws.amazon.com/context/latest/userguide/what-is-cross-region.html
    title: AWS Context — Cross-Region considerations (user guide; the supported-Regions page sits beside it)
  - id: context-summit-blog
    resource: https://aws.amazon.com/blogs/machine-learning/context-intelligence-for-your-data-and-ai-agents-at-scale/
    title: Context intelligence for your data and AI agents at scale (AWS blog, written before general availability; also announces S3 annotations as generally available)
  - id: mkb-ga
    resource: https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-bedrock-managed-knowledge-base/
    title: Amazon Bedrock Managed Knowledge Base is now generally available (What's New, June 2026)
  - id: mkb-create
    resource: https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-create.html
    title: Create a managed knowledge base (Bedrock user guide)
  - id: mkb-custom
    resource: https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-ds-custom.html
    title: Custom data source for a managed knowledge base (Bedrock user guide)
  - id: mkb-direct-ingestion
    resource: https://docs.aws.amazon.com/bedrock/latest/userguide/kb-direct-ingestion.html
    title: Ingest changes directly into a knowledge base (Bedrock user guide)
  - id: mkb-query-config
    resource: https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-test-config.html
    title: Configure and customize queries for managed knowledge bases (Bedrock user guide)
  - id: mkb-quotas
    resource: https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-quotas.html
    title: Service quotas for managed knowledge bases (Bedrock user guide)
  - id: mkb-acl-boundary
    resource: https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-ds-box-acl.html
    title: Document-level access controls — ACL awareness is not authorization (Bedrock user guide)
  - id: mkb-acl-blog
    resource: https://aws.amazon.com/blogs/machine-learning/fine-grained-access-control-for-amazon-bedrock-managed-knowledge-base-tools/
    title: Fine-grained access control for Amazon Bedrock Managed Knowledge Base tools (AWS blog)
  - id: mkb-latency-blog
    resource: https://aws.amazon.com/blogs/machine-learning/build-multi-tenant-agentic-chat-applications-on-enterprise-data-with-amazon-bedrock-managed-knowledge-base/
    title: Build multi-tenant agentic chat applications on enterprise data with Amazon Bedrock Managed Knowledge Base (AWS blog; source of the observed indexing times)
  - id: mkb-pricing-blog
    resource: https://aws.amazon.com/blogs/machine-learning/migrate-to-amazon-bedrock-managed-knowledge-base-with-your-coding-agent/
    title: Migrate to Amazon Bedrock Managed Knowledge Base with your coding agent (AWS blog; source of the storage and retrieval prices)
  - id: quick-acl
    resource: https://docs.aws.amazon.com/quick/latest/userguide/s3-acl.html
    title: Document-level ACLs for S3 knowledge bases (AWS Quick user guide)
relationships:
  - to: brainstorming-2026-05-27-artifact-store
    type: builds_on
  - to: adr-2026-05-29-aws-backend-selection
    type: builds_on
  - to: requirements
    type: constrained_by
generated:
  by: "axians-analyst/claude-sonnet-5-5"
  at: 2026-12-02T11:06:27Z
---

# AWS Context and Bedrock Managed Knowledge Bases — What Arkeology Could Leverage or Retire

## Description

AWS announced AWS Context as generally available on 2026-12-01. It is a governed context graph that
agents reach through a hosted MCP server, and it reads documents through Bedrock Managed Knowledge
Bases. This session asks a narrower question than "does it replace Arkeology": which of Arkeology's
self-made tooling could AWS now provide, and which new capabilities would that open, without losing
what the product is for — an artifact written mid-session and found immediately afterwards, behind a
cross-namespace gate. Nothing here is decided; the operator has not yet chosen a direction.

## Decisions

### Locked

_None._

### Pending

- **D1** — Is immediate write-then-search a hard requirement or a preference, and what is the
  threshold? The vision's pre-mortem says agents skip writing when writes feel slow, which argues for
  a hard requirement. *Analyst's lean, not a decision:* a hard requirement whose threshold is seconds,
  not milliseconds, to be settled by the spike in D4. Today a write is searchable the moment it
  returns; with a managed knowledge base it would become "searchable a few seconds after acceptance"
  (see Research Findings).
- **D2** — Which of Directions 1–4 (see Selected Directions) to pursue, and in what order.
  *Analyst's lean:* Directions 1 and 3 under one spike, Direction 2 after Direction 1 holds,
  Direction 4 parked.
- **D3** — Whether Direction 1 reopens the accepted backend-selection decision, and how it relates to
  Phase 15, the breaking release now in flight: fold it in, follow it, or keep it separate.
- **D4** — Whether to authorise a time-boxed spike, and the pass/fail thresholds. The operator sets
  the thresholds before the run, as the hybrid-search backlog item already requires for its own
  experiment.
- **D5** — Whether the vision's Product Boundaries line excluding "teams already using a dedicated
  knowledge management pipeline" should be revisited now that AWS offers one. The product manager owns
  the vision; it is recorded here so it is not lost.

### Closed — Not Applicable

_None._

## Problem Statement

Can Arkeology use AWS Context, or the Bedrock Managed Knowledge Base underneath it, to remove tooling
it built itself, or to offer capabilities it lacks today? The constraints any answer must respect:

- A written artifact must be searchable almost immediately; the 2026-05 backend decision rejected
  knowledge bases for exactly this (brainstorming-2026-05-27-artifact-store D5).
- S3 stays the home of artifact content, and S3 object annotations stay the sole durable copy of the
  link fields (the annotation-backed link storage decision).
- The cross-namespace gate — tier plus visibility — is the project's highest-risk code and is currently a
  soft control, because S3 Vectors authorises per index (requirements C-04).
- No fallback or second path may be built to work around a missing AWS feature; an unsupported
  deployment fails fast at startup.
- Deployments run in a region where S3 object annotations exist; `.env.example` uses eu-west-1, and
  where real deployments run is not documented here.

## Research Findings

As of 2026-12-02, from the sources in the frontmatter. Vendor statements are claims; items marked
*unmeasured* or *not confirmed* are not established.

### AWS Context (generally available in us-east-1, us-west-2 and eu-west-1)

- **What it is.** A graph of entities and typed relationships, stored in Amazon Neptune Analytics,
  built from the metadata and knowledge of connected sources. The data stays in the source; the graph
  holds metadata and extracted knowledge.
- **Sources.** Through the Glue Data Catalog: S3 (general purpose and table buckets), Redshift,
  Aurora, RDS, DynamoDB and others; the Glue connection also brings S3 annotations in as metadata.
  Documents arrive through a Bedrock Managed Knowledge Base (SharePoint, OneDrive, Google Drive,
  Confluence, Box, Salesforce, ServiceNow, Zendesk, web crawler, S3). In preview: ontologies, the
  feedback loop, Databricks and Snowflake catalogs, several further sources.
- **Code repositories.** The operator reports that a code-repository connector was announced at the
  keynote as "coming soon". The announcement, the product and features pages and the user guide read
  for this session name no code-repository connector, date or scope. Watch item only.
- **Documents.** Context does not ingest documents itself. It connects to a Managed Knowledge Base
  (and provisions one when none exists), runs ontology-guided entity extraction over what the
  knowledge base sends, and copies each document's access control list onto the nodes it builds.
- **Consumption.** A hosted MCP server at `https://context-mcp.<region>.api.aws/mcp` (Streamable
  HTTP, requests signed with IAM credentials). Read tools: `SearchAgentContext`,
  `TraverseAgentContext`, `AgenticRetrieve` and its streaming form, `ExecuteSql` (read-only, over Glue
  tables), `RetrieveKnowledgeBase`. Also SDKs, APIs and an AgentCore Gateway target.
- **Write routes.** There is no tool that stores a document. Two routes exist: `PutTrace` submits
  raw agent traces, which trace analysis turns into proposed change sets (public preview; the default
  curation policy holds them for review; at most 100,000 trace documents per Agent Context);
  `CreateChangeSet` applies direct graph changes — nodes, relationships, retrieval instructions —
  immediately when no curation policy holds them. Whether a node can carry a whole document's text and
  be searched like one is not documented in the pages read.
- **Background quality work (vendor claims).** Entity resolution across sources, staleness detection,
  contradiction detection, preference for canonical over stale documents using lineage, authority
  ranking, and assertion-style evaluation scenarios for the graph.
- **Identity.** Every request is authorised for the identity that signs it; verified end-user
  identity can be propagated (IAM Identity Center, OIDC) through STS.
- **Limits.** 20 Agent Contexts per account; 20 connections per Agent Context; no cross-Region access
  — each source, Glue connection and knowledge base must be in the Agent Context's Region.
- **Price.** $0.04 per agent-unit for agentic operations; graph storage free for eligible first-party
  AWS structured sources and $5 per GB-month otherwise. Budgets and customer-managed keys are "coming
  soon".

### Bedrock Managed Knowledge Base (generally available since June 2026; Dublin, Frankfurt and London among its regions)

- **What it does.** Managed parsing, chunking, embedding, vector storage, reranking and hybrid search
  (`Retrieve`), plus `AgenticRetrieveStream`, which splits a query into subqueries across several
  knowledge bases. The managed embedding model is included; a customer model (Titan Text v2 at 1024
  dimensions, among others) can be chosen but disables the managed reranker, and the embedding type
  cannot change after creation.
- **Connectors.** S3, Box, Confluence (Cloud and Data Center), Dropbox, SharePoint Online, Google
  Drive, OneDrive, Salesforce, ServiceNow, Zendesk, web crawler, and a custom connector. No git host.
- **Direct ingest.** A custom data source takes documents through the `KnowledgeBaseDocuments` API
  with no sync step. An S3 data source supports it too, but the same change must then be made in S3 or
  the next sync overwrites it, and direct ingest and sync must not run at once. Ingest is
  asynchronous: STARTING, PENDING, IN_PROGRESS, TEXT_INDEXED, INDEXED. An AWS blog reports plain text
  queryable in 2 to 3 seconds on an idle knowledge base with small documents, PDFs slower, and
  queueing under load; it says explicitly that these are not service-level commitments.
- **Filters.** The managed-knowledge-base guide lists equals, greaterThan, lessThan, in and notIn
  (range operators also take ISO-8601 date-times), with andAll and orAll; `startsWith` and
  `stringContains` are unsupported. `listContains` exists as a knowledge-base filter operator and is
  not among the managed exclusions — *not confirmed for managed knowledge bases*. For an S3 source the
  metadata comes from a sidecar file named `<file>.metadata.json`.
- **Enumeration.** `ListKnowledgeBaseDocuments` pages through a data source's documents; its request
  carries no metadata filter. `Retrieve` needs query text. No filter-only listing was found.
- **Access control.** ACL-aware filtering keeps the source's permissions at ingestion and returns only
  documents the supplied user may see. AWS documents it as "not a security boundary": the caller
  passes the user id and the service does not authenticate end users. On S3 sources a document without
  an ACL entry is not ingested, ACL changes apply after the next sync, and a query without a user
  context returns nothing from an ACL-enabled source. The AWS Quick guide for the same S3 scheme adds
  that enabling ACLs is permanent for a knowledge base — *not confirmed for Bedrock*. A hard boundary
  would instead come from IAM on `bedrock:Retrieve` for each knowledge base, which the Context MCP
  server's `RetrieveKnowledgeBase` tool uses with the caller's own permissions.
- **Quotas.** 10,000 managed knowledge bases per account per Region; 200 data sources and 10 TB of raw
  data per knowledge base; 600 `Retrieve` requests per minute per knowledge base; 300
  `AgenticRetrieveStream` requests per minute per account; 10,000 query characters.
- **Price.** $5 per GB-month of stored raw data (vector storage, parsing, managed embedding and
  ingestion included) and $1 per 1,000 retrieval requests; agentic retrieval is billed separately and
  its rates were not read.

### S3 annotations

An AWS blog written at the New York Summit lists S3 annotations as generally available, with annotation
tables that flow into managed Iceberg tables queryable through Athena. Arkeology already requires
annotations as the sole durable store of commit references, sources, relationships, revision history
and verification events. The Glue connection in Context ingests annotations as metadata.

### Project facts that frame the options

- The 2026-05 decision rejected a knowledge base because it "requires pre-provisioning a Knowledge Base,
  configuring data sources, and triggering periodic sync", whose latency "breaks the immediate
  write-then-read workflow" (brainstorming-2026-05-27-artifact-store D5).
- Related backlog items: the hard cross-namespace boundary (B-5), hybrid search evaluation (B-21),
  citing-synthesis lookup without a scan (B-22), recency-weighted ranking (B-6), the retrieval-quality
  benchmark harness (B-1).
- The write-latency requirement NFR-13 (a write must finish in under 2 seconds, as the backend-selection
  decision cites it) was written for a synchronous store.

## Ideas Explored

All ideas, before filtering. `I` numbers are referenced from Clusters.

- **I1** — Replace S3 Vectors and the Titan embedding path with a Managed Knowledge Base; S3 stays the
  system of record.
- **I2** — Use an S3 data source on the artifact bucket, with sidecar metadata files, direct ingest
  for immediacy and a data-source sync as the repair path in place of `reconcile_index`.
- **I3** — Use a custom data source, so the knowledge base holds the content too (in tension with
  "content lives only in S3").
- **I4** — Ingest each H2 section as its own document with "no chunking", to keep section-level
  embedding.
- **I5** — Choose between the managed embedding model (reranker available) and Titan v2 (continuity
  with today, no managed reranker).
- **I6** — One knowledge base per namespace, with IAM on each knowledge base's ARN, and one shared
  knowledge base for tier 3.
- **I7** — Search several namespace knowledge bases in one call with `AgenticRetrieveStream`.
- **I8** — Host Arkeology centrally behind IAM instead (the first candidate of the hard-boundary
  backlog item); the knowledge-base route may make it unnecessary.
- **I9** — Publish tier-3 shared artifacts through a knowledge base into Context, so organisation-wide
  agents read ADRs beside the data catalog.
- **I10** — Mirror sources, relationships and commit links into the Context graph as nodes and edges
  through change sets, so reverse lookups and multi-hop traversal become native.
- **I11** — Link an artifact to the Glue tables or data assets it concerns, through ontology grounding.
- **I12** — Replace or augment the freshness checks with Context's staleness and contradiction
  detection.
- **I13** — Send session summaries or traces to `PutTrace`, so Context learns skills from agent
  sessions; the default policy holds the results for human review.
- **I14** — Use Context's curation queue as the human review path for promoting tier 2 to tier 3, or
  for recording verification.
- **I15** — Use Context's evaluation scenarios as the retrieval-quality harness (B-1), once artifacts
  are in a context.
- **I16** — Enable S3 annotation tables, so Athena can answer "which syntheses cite this artifact"
  (B-22) and analytics over links and provenance, without a second copy.
- **I17** — Publish artifacts as Glue "skill assets" (preview) attached to the data assets they
  describe.
- **I18** — When the code-repository connector ships, let entity linking replace the manual post-commit
  linking protocol and its cursor (B-19).
- **I19** — Run Context's MCP server and Arkeology side by side with no integration, and let agent
  guidance say which to ask for what.
- **I20** — Do nothing technical: record how Arkeology differs from Context in the vision and
  pre-mortem.

## Clusters

- **A — Replace the index layer** (I1–I5): the largest deletion of self-made code; no Context
  dependency.
- **B — Hard boundary and federation** (I6–I8): answers the hard-boundary backlog item; needs A.
- **C — Context as a read and graph layer** (I9–I11, I17, I19): little or no deletion; new
  capability; Context, preview-dependent in places.
- **D — Quality and governance signals** (I12–I15): new capability; depends on artifacts being inside
  a context; several parts are preview.
- **E — Annotation analytics** (I16): reverse lookups without a second copy; independent of A–D.
- **F — Watch and position** (I18, I20): costs nothing now; I18 waits on an undated announcement.

Two independent layers sit under these clusters. The Managed Knowledge Base (A, B) removes self-made
code and does not need Context. Context (C, D) needs a knowledge base underneath it and removes little
of our code.

## Selected Directions

*Proposed by the analyst; not yet confirmed, rejected or reordered by the operator.*

1. **Swap the index layer** (cluster A). S3 stays the system of record; a Managed Knowledge Base
   replaces S3 Vectors, the Titan embedding client and the section pipeline; a data-source sync could
   shrink `reconcile_index`. *Removes:* the largest part of the self-made index machinery — the
   vectors client, dimension rules, numbered vector keys, `ENHANCED`-mode handling, metadata-budget
   guards, startup checks on the index and the embedding model, and most of the failure-log repair
   path. *Needs:* answers to Q1–Q6; reopens the backend-selection decision (D3).
2. **Hard boundary through one knowledge base per namespace** (cluster B). Answers the hard-boundary
   backlog item with IAM instead of a soft gate. *Needs:* Direction 1 first; Q7.
3. **Context as a read layer** (cluster C). Tier-3 shared artifacts reach organisation-wide agents
   through a knowledge base and Context, beside the data catalog. *Removes:* nothing. *Adds:* graph
   traversal, contradiction detection, one place for business agents. *Needs:* a knowledge base to
   exist (Direction 1 builds one); a deployment in eu-west-1, us-east-1 or us-west-2.
4. **Graph projection** (I10). A derived third store mirroring sources and relationships into Context.
   *Needs:* Q8; the operator's ruling on a derived second copy, as the annotation-backed decision
   treats the vector copy of commit references.

*Analyst's lean:* Directions 1 and 3 under a single spike, because Direction 3 needs the knowledge base
Direction 1 builds; Direction 2 follows if Direction 1 holds; Direction 4 and the code-repository
connector wait. Cluster E (annotation tables) is cheap to check on its own.

## Techniques Used

- Feature-to-feature mapping — each piece of self-made tooling set against the AWS capability that
  might replace it; surfaced that most removable code sits at the knowledge-base layer, not in Context.
- Perspective shift — splitting "AWS Context" into the knowledge-base layer and the Context layer;
  surfaced that the two decisions are independent.
- Not yet applied: Inversion, Constraint removal and Provocation, which are to be posed to the operator
  as questions at the Challenge step.

## Assumptions Challenged

- *"A knowledge base cannot meet write-then-search; sync latency rules it out"* (the 2026-05 decision).
  Weakened, not overturned: direct ingest exists and is asynchronous, with vendor-observed 2 to 3
  seconds for plain text on an idle knowledge base. Our own measurement is outstanding (Q1).
- *"Knowledge-base ACLs could give a hard cross-namespace boundary."* No. AWS documents ACL awareness as
  filtering on a caller-supplied identity, not a security boundary. A hard boundary needs IAM per
  knowledge base or Context's verified identity propagation.
- *"Context ingests documents and covers code repositories."* Documents arrive through a Managed
  Knowledge Base, not Context itself; the code-repository connector is announced, not documented.
- *"Context would replace much of our tooling."* Not supported: it has no document write path and
  removes little code; the larger removal is at the knowledge-base layer.
- *"The vision's boundary on teams with a dedicated knowledge management pipeline still reads right."*
  Flagged, unresolved (D5).

## Open Questions

- **Q1** — How long from direct ingest to searchable under our write pattern: one section at a time,
  bursts from bulk writes and migration, queueing under load? And what becomes of the write tool's
  contract: wait until the text is queryable, which adds seconds to a write bounded at under 2 seconds,
  or return on acceptance and let an immediate search miss it?
- **Q2** — Is `listContains` supported on managed knowledge bases? `tags` filtering depends on it.
- **Q3** — With no metadata-filtered listing, where do `list_artifacts`, link proposals and reconcile
  get their enumerations — S3 listing plus metadata reads — and is that acceptable?
- **Q4** — The search contract documents `score` as cosine similarity in [−1, 1], and the ranking
  requirement is final; a managed knowledge base returns reranked relevance. What changes, and through
  which process?
- **Q5** — S3 sources need a sidecar metadata file per document, and ACL entries if enabled. Is that a
  second copy of metadata beside S3 object metadata and annotations, and who keeps it in step?
- **Q6** — Can section-level retrieval units survive (each H2 section as its own document, no
  chunking), and what does that do to ids, the per-artifact ceiling and the hit-to-artifact collapse?
- **Q7** — Do per-namespace knowledge bases isolate hard in practice, how do tier and visibility map to
  knowledge-base placement, and does `AgenticRetrieveStream`'s 300 requests per minute per account
  fit a cross-namespace search?
- **Q8** — Can a Context change-set node carry and serve a whole document, and which node types and
  quotas apply outside ontologies? (Direction 4.)
- **Q9** — What does the managed knowledge base cost against S3 Vectors plus Titan for the target
  corpus? Not computed.
- **Q10** — Where do real deployments run? Context exists in three regions only, and the example
  environment file says eu-west-1.
- **Q11** — Is ACL enabling permanent, and is a document without an ACL entry excluded, on Bedrock
  managed knowledge bases as well as in the AWS Quick guide?
- **Q12** — Annotation tables: how fresh are they, do our annotation payloads fit their schema, and is
  an Athena dependency acceptable against the no-extra-store rule? (Cluster E.)
- **Q13** — When does the code-repository connector ship, and which hosts and entities does it cover?

## Resolved Questions

- **Does Context cover code repositories?** Operator, 2026-12-02: announced as "coming soon" at the
  keynote. The docs read show no connector; recorded as a watch item.
- **Does Context ingest documents itself?** No. Operator and documentation agree: documents enter
  through a Bedrock Managed Knowledge Base.
