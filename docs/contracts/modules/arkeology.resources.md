---
type: Contract
id: arkeology.resources
title: arkeology.resources
description: The MCP resource surface — five pure read-only schema resources describing the artifact model, the server instructions string that points a connecting client to them, two client-backed data resources returning artifact content and an index of readable artifacts, all under the arkeology:// scheme, plus the ui:// resource serving the Arkeology Studio MCP App and declaring its content-security policy.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p4-t18-mcp-resources.md
    title: T18 — MCP Resources
    last_modified: 2026-12-15T14:33:23Z
  - resource: docs/specs/p10-t42-mcp-data-resources.md
    title: T42 — MCP Data Resources
    last_modified: 2026-11-15T20:19:59Z
  - resource: docs/specs/p11-t43-mcp-app-infrastructure.md
    title: T43 — MCP App Infrastructure and arkeology_studio Tool
    last_modified: 2026-11-09T18:17:40Z
  - resource: .docs/reviews/architecture-review-2026-11-15-arkeology-phases-9-10-12.md
    title: "Architecture review — Arkeology, plan phases 9, 10 and 12"
  - resource: docs/specs/p15-t77-open-type-list.md
    title: T77 — Open Type List
    last_modified: 2026-11-15T19:58:25Z
  - resource: docs/specs/p15-t78-create-update-split.md
    title: T78 — Split Writing into create_artifact / update_artifact; Drop overwrite
    last_modified: 2026-12-22T14:58:42Z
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
  - resource: docs/specs/p15-t85-link-gate-withheld.md
    title: "T85 — Cross-Namespace Gate on sources and relationships, with the {withheld: n} Marker"
    last_modified: 2026-12-16T12:04:53Z
  - resource: docs/specs/p15-t89-schema-resource.md
    title: T89 — Schema Resource Rewrite
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p15-t95-snippet-slimming.md
    title: "T95 — Snippet Slimming: Behaviour Stays in the Project, Mechanics Move to the Server"
    last_modified: 2026-12-22T22:42:24Z
generated:
  by: "axians-tech-writer/claude-opus-5"
  at: 2026-09-04T00:00:00Z
revised:
  by: "axians-architect/claude-opus-5-6"
  at: 2026-12-22T16:16:03Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-fable-5-2"
    at: 2026-11-15T21:22:34Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.resources

## Scope

The MCP resource boundary. Resources differ from tools in that a host may fetch them without an
agent deciding to — so their URI scheme, their purity, and their gate behaviour are a contract with
the host, not just with a calling agent.

Two URI schemes are served, and the distinction is load-bearing. `arkeology://` resources are data:
schema documents and artifact content. `ui://` serves the Studio MCP App itself — the host renders
it as a sandboxed iframe, so its declared content-security policy is a security boundary, not a
presentation detail.

## Symbols

### register_resources

```python
def register_resources(app: fastmcp.FastMCP) -> None: ...
```

**Errors**

None. Registration is pure bookkeeping over static content functions.

**Invariants**

- Registers exactly the five `arkeology://schema/*` resources: `artifact`, `tiers`, `visibility`,
  `types`, and `query-strategy`.
- All five are **read-only, pure, and require no injected AWS client**. They describe the model, so
  they must be fetchable on a deployment whose AWS access is broken — that is precisely when an
  agent needs to know the schema.
- Safe to call at module load time, before any client exists.
- **The content is derived from constants where one exists.** The recommended types come from
  `RECOMMENDED_ARTIFACT_TYPES`, the single source of truth, and are never restated independently; the
  description length limit and the number of commit references the `list_artifacts` filter searches
  come from their constants too. The type list is presented as recommended: a type outside it is
  accepted.
- **`arkeology://schema/artifact` is the field reference: every field has an entry, and every entry
  names a field.**
  - A field is a key of a `read_artifact` response, of a `list_artifacts`, `search_artifacts` or
    `synthesise_artifacts` entry, or of a create or update response, or the create parameter `id`.
  - `file_extension` and `if_match` are described inside the entries of `artifact_id` and
    `last_edited_ulid`. Keys that describe a call rather than an artifact are not fields: `score`,
    `skipped_malformed_count`, `truncated`, `included`, `sections_indexed`, `failure_logged` and the
    `check_synthesis_freshness` report lists.
  - Each entry is one heading of the form `` ### `name` ``, and no other heading has that form.
  - A change that adds, removes or renames a field, or changes its meaning, type, update rule or
    where it appears, amends its entry in the same change.
- No schema resource names, as a code span, a tool, parameter or field the server refuses as removed.

**Preconditions**

- Called once, from server module load.

**Postconditions**

- Five schema resources are resolvable on the app.
- Their content is identical across calls and across deployments — no namespace, no configuration, and
  no live data leaks into a schema resource.

### server_instructions_content

```python
def server_instructions_content() -> str: ...
```

Returns the instructions string the server sends every connecting client in the `instructions` field
of the MCP initialize result.

**Errors**

None. It returns a fixed string.

**Invariants**

- **Static.** Nothing in it comes from the environment, the configuration, the project or the session,
  so it holds no secret and is identical for every client of every deployment. It needs no AWS client.
- At most 1,024 characters.
- **The first 512 characters stand alone** and state when to use Arkeology: search before work that
  earlier sessions may have covered; write what a later session will want; after a commit, offer to
  link what the session wrote to it, only with the operator's confirmation. They also say that the
  project's `AGENTS.md` records what must never be written. They contain the phrases `search before`,
  `later session` and `confirmation`, and `AGENTS.md`.
- The rest points to the `arkeology://schema/` resources for the fields, the types, the tiers, the
  visibility rules and the query strategy.
- It names no tool, parameter or field as a code span and states no step of the commit-link protocol,
  which `arkeology://schema/query-strategy` and the tool descriptions carry.
- Every `arkeology://` URI it names is one `register_resources` or `register_data_resources` registers,
  except the prefix `arkeology://schema/`, which names the group.

**Preconditions**

- None. It may be called at module load time, when the FastMCP app is constructed.

**Postconditions**

- The instructions a connected client receives equal the returned string.

### register_data_resources

```python
def register_data_resources(
    app: fastmcp.FastMCP,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    bedrock: BedrockClientInterface,
) -> None: ...
```

**Errors**

None at registration. Each registered handler catches every exception and returns a Markdown error
body rather than raising, because a resource read has no structured error channel the way a tool
result does. The body's heading is `# Error: <code>`, with the tool's error code, or `internal_error`
for an exception, and the message follows it.

**Invariants**

- Registers exactly two resources, both `mime_type="text/markdown"` and both annotated
  `audience: ["user"]` — they are aimed at a person reading, not an agent parsing.
- `arkeology://artifact/{id*}` uses the RFC 6570 **wildcard-path** parameter `{id*}`, not a plain
  `{id}`. `id` is the full S3 key `{write_prefix}/{bare_id}{extension}`, which contains `/`; a
  plain segment parameter matches one segment only and would reject every real artifact id.
  Changing `{id*}` back to `{id}` breaks the entire resource.
- `arkeology://artifact/{id*}` applies **the same cross-namespace gate and the same redaction as
  `read_artifact`**, by delegating to it. A resource read bypasses neither, and must never come to.
  Like the tool, it applies no in-force view: an archived, deprecated or draft artifact is returned.
- An id with no `/` reaches the handler and gets `read_artifact`'s `validation_error` as the Markdown
  error body. The resource adds no check of its own.
- `arkeology://artifacts` delegates to `list_artifacts` with **every filter at its default**, so it
  lists exactly what that tool lists by default: the in-force artifacts, own-namespace ones **plus**
  foreign ones that pass the cross-namespace gate (`tier == 3` and `visibility == "shared"`). A
  draft and an artifact with no lifecycle status are listed; an archived or deprecated one is not. It
  must not be narrowed to the own namespace without also narrowing `list_artifacts`: the resource
  exists to mirror the tool, and a reader who can reach a shared artifact through `list_artifacts` or
  `search_artifacts` would otherwise find it absent from the human-facing index.
- `arkeology://artifacts` **never** passes `include_links=True` or `include_revision_history=True`. The
  index renders identifier, title, type and description only, so a read of it costs `list_artifacts`'
  single enumeration of the index and reads no S3 object annotation, however many artifacts it lists.
  An index that asked for either would pay annotation reads per listed artifact for values it never
  shows, and could fail whole on one failed read.
- Neither resource returns verifications, a flag computed from them, or a revision history.
- A handler failure returns a Markdown error body, never an empty document — an empty listing and a
  failed listing must stay distinguishable to a reader.
- The per-artifact `lastModified` annotation is **deliberately waived** on the template resource: a
  resource template declares its annotations once at registration and cannot vary them per id, and
  the pinned SDK's per-read content channel has no annotations field. No last-modified value is
  derived for a read, since nothing could emit it. The static `audience: ["user"]` annotation is
  emitted because it is identical for every read.

**Preconditions**

- Must be called **after** the AWS clients are constructed — from tool registration, not at module
  load time. Registering these at import time would capture clients that do not yet exist.

**Postconditions**

- Both data resources are resolvable and return fresh content on every read; nothing is cached.
- No resource ever returns content the caller may not read, or a link `read_artifact` would withhold.

### register_ui_resource

```python
def register_ui_resource(app: fastmcp.FastMCP) -> None: ...
```

Registers the single `ui://arkeology-studio/index.html` resource, which returns the bundled
`arkeology/static/arkeology-studio.html` as text. This is the resource
`arkeology_studio`'s `resource_uri` app config points at; without it that tool has nothing to
render.

**Errors**

Registration itself cannot fail. A read fails only if the packaged HTML asset is missing from the
installed distribution, which surfaces as the underlying `importlib.resources` error.

**Invariants**

- No `mime_type` is set explicitly. FastMCP auto-resolves `ui://` resources to
  `text/html;profile=mcp-app`, which is the MIME type a host requires to render an MCP App iframe
  rather than displaying the HTML as raw text. Setting `mime_type` by hand overrides that
  resolution and breaks rendering.
- The resource is **static** — it takes no AWS clients and holds no state, which is why it is
  registered at module load time alongside `register_resources` rather than after client
  construction.
- The HTML is read from the installed package via `importlib.resources`, never from a path relative
  to the source tree, so it resolves identically from a wheel, an editable install, and a zipapp.
- The app is a single self-contained file. It has no build step, which is what makes the design
  token layer (see `docs/contracts/design/arkeology-studio-tokens.html`) plain CSS custom
  properties rather than DTCG.

- The app renders an artifact's content as it receives it, frontmatter included. It never strips or
  hides the frontmatter, so a reader sees where links were withheld.

**Content-security policy**

The resource is registered with `AppConfig(csp=ResourceCSP(resource_domains=...))`. That allow-list
is the app's **complete** set of permitted external origins; a host is entitled to block anything
outside it. The allow-list is:

| Origin | Loaded for |
|---|---|
| `https://unpkg.com` | the MCP Apps client extension bridge |
| `https://cdn.jsdelivr.net` | Markdown rendering, HTML sanitisation, and Mermaid diagram rendering |

- The allow-list is an **origin** allow-list, not a package or version allow-list. Permitting an
  origin permits every asset served from it, so widening it widens the app's script-execution
  surface — it is a security decision, not a dependency bump.
- Adding an origin here without a corresponding load in the HTML grants reach the app does not
  need; adding a load to the HTML without the origin here produces a silent runtime failure in a
  CSP-enforcing host. The two must be changed together.
- HTML sanitisation of artifact content is not delegated to the CSP. The app sanitises rendered
  Markdown itself, and the `npm test` link-sanitisation guard covers that; the CSP bounds where
  code may be *fetched from*, not what the app does with artifact text.

**Preconditions**

- May be called at module load time; requires no AWS clients.

**Postconditions**

- `ui://arkeology-studio/index.html` is resolvable and returns the app HTML verbatim on every read;
  nothing is cached and no artifact data is embedded in it.
