---
type: Contract
id: arkeology.tools.studio
title: arkeology.tools.studio
description: The arkeology_studio MCP tool — triggers the inline MCP Apps visual artifact browser on supporting hosts and returns a bounded plain-text listing on non-supporting hosts, never coercing a failure into an empty listing.
tags: []
okf_version: "0.2"
sources:
  - resource: docs/specs/p11-t43-mcp-app-infrastructure.md
    title: T43 — MCP App Infrastructure and arkeology_studio Tool
    last_modified: 2026-11-09T18:17:40Z
  - resource: docs/specs/p11-t44-browser-ui.md
    title: T44 — Browser UI (HTML/JS)
    last_modified: 2026-12-22T22:42:24Z
  - resource: docs/specs/p10-t42-mcp-data-resources.md
    title: T42 — MCP Data Resources
    last_modified: 2026-11-15T20:19:59Z
  - resource: docs/specs/p15-t79-provenance.md
    title: "T79 — Provenance: generated / revised; Drop date, author_role, timestamp"
    last_modified: 2026-12-22T14:46:52Z
  - resource: docs/specs/p15-t80-revision-history.md
    title: "T80 — Revision-History Annotation + Shared Compare-and-Swap Append Helper"
    last_modified: 2026-12-22T16:28:38Z
  - resource: docs/contracts/modules/arkeology.tools.list.md
    title: arkeology.tools.list
    last_modified: 2026-12-22T16:16:03Z
generated:
  by: "axians-tech-writer/claude-opus-5"
  at: 2026-09-04T00:00:00Z
revised:
  by: "axians-architect/claude-opus-5-6"
  at: 2026-12-22T16:47:28Z
verified:
  - by: "human:mlnrt"
    at: 2026-10-07T08:09:33Z
  - by: "axians-architect/claude-opus-5-6"
    at: 2026-12-22T21:43:47Z
---

# arkeology.tools.studio

## Scope

The human reading entry point. It is the only tool whose result is aimed at a person rather than an
agent, and the only one returning a `ToolResult` rather than a plain dict — because its job is to
hand rendering to a UI extension where one exists.

## Symbols

### arkeology_studio

```python
async def arkeology_studio(
    *,
    settings: Settings,
    s3: S3ClientInterface,
    vectors: VectorsClientInterface,
    ctx: Context,
) -> ToolResult: ...
```

**Errors**

Never raises. A failure is returned as a structured error `ToolResult` with `is_error=True` and
`structured_content` carrying `error` and `message`.

**Invariants**

- Always returns a `ToolResult` carrying a short `content` block for the LLM, on every path.
- On a **UI-supporting host**, `structured_content` is **omitted**. The iframe loads the artifact
  list itself on mount, so duplicating it in the tool result would spend context for nothing.
- On a **non-supporting host**, `structured_content` is populated with `write_prefix`, `artifacts`,
  and `total_count`, so the client gets a usable listing without a second `list_artifacts` call.
- The fallback listing is **bounded** by `FALLBACK_LISTING_CAP` (50), because it is destined for an
  agent's context window and an unbounded store would fill it.
- The cap keeps the **50 most recently revised** artifacts, not an arbitrary 50. The listing is ordered by
  effective revision time **descending**, tie-broken by `artifact_id` **ascending**, and the cap slices
  the head of that order. The effective revision time is `revised.at`, or `generated.at` for an artifact
  never revised. Times are compared as parsed instants, never as text, because a stored value may carry
  any UTC offset, and a value that does not parse sorts last. The tie-break is what makes the result
  **stable**: without it, two artifacts sharing a time could swap places between identical calls, and
  which one survived the cap would vary run to run. `total_count` is right whatever the order, so it does
  not reveal a wrong one.
- The fallback calls `list_artifacts` with no filter, view or option, so the listing is that tool's
  default view, its entries carry no link field and no revision history, and the call reads no
  annotation.
- `total_count` carries the full **pre-cap** match count, so a truncated listing can never be
  mistaken for a complete one. Reporting the post-cap length here would hide that the cap applied.
- A failure of the inner `list_artifacts` call is surfaced as a structured error — **never** coerced
  into an empty listing, and never capped or reordered. An empty listing and a broken listing must
  remain distinguishable.
- The underlying cross-namespace gate is inherited from `list_artifacts`; this tool adds no access
  control of its own and must not weaken it.
- When this tool is active and the browser UI triggers `read_artifact`, `list_artifacts`, or
  `search_artifacts` on a user's behalf, the calling agent must not summarize, reformat, or
  interpret the result — the UI handles rendering, and the agent's role ends after the initial
  invocation.

**Preconditions**

- `ctx` is the FastMCP request context; host UI capability is detected from it rather than
  configured.
- The tool is registered with its `resource_uri` app config pointing at the bundled HTML asset.

**Postconditions**

- Host UI support determines the shape of `structured_content` on every path that reaches the
  fallback logic — omitted (host supports the UI extension), populated with the listing, or an
  error payload from a failed inner `list_artifacts`.
- A fourth shape exists and callers must handle it: the outer catch-all, on an unexpected
  exception anywhere in the tool, returns `is_error=True` with the message in `content` and **no**
  `structured_content` at all. A host that reads errors only from `structured_content` sees
  nothing on this path, so error detection must key on `is_error`, with `content` as the fallback
  message source. The four shapes together are exhaustive.
- The returned listing, when present, reflects only artifacts the caller's namespace may read.
