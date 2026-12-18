# LeanIX

Connects to LeanIX so you can read factsheets, run GraphQL queries, link discovered items, and create automation templates.

**Ask your agent**

- Which factsheets have no owner assigned yet?
- What applications depend on this business unit?
- Which automation templates exist for snapshots?

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="LeanIX tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install leanix-agent
```

**What needs your approval.** Anything that changes data asks first, for example `leanix_graphql_upload`, `leanix_ingest_factsheets`, `leanix_leanix_discovery_linking_v1_bulk_link`, `leanix_leanix_discovery_linking_v1_link`.

## Overview

`leanix-agent` wraps the SAP LeanIX (Enterprise Architecture Management) REST and
Pathfinder GraphQL surface with typed, deterministic MCP tools, and ships an
optional Pydantic-AI agent server for agent-to-agent (A2A) orchestration. It
provides:

- **`LeanixApi`** — a REST facade over the Pathfinder API for FactSheet operations,
  with `GraphQL` for flexible Pathfinder queries and `get_client()` to build a
  client straight from the environment.
- **30+ LeanIX service domains** exposed as typed MCP tools, one per API operation (Pathfinder,
  Metrics, MTM, Discovery, Integrations, Webhooks, and more), filtered dynamically
  to keep the agent context lean.
- **Dynamic meta-model introspection** for zero-hallucination GraphQL schema
  discovery, plus interactive OAuth, OIDC delegation, and technical-user
  authentication.
- **Live ontology and governed graph sync** through verified graph authority,
  bounded partial-response handling, and native atomic ChangeEnvelope writes.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-start: **[Installation](installation.md)** — pip, source, extras, and the prebuilt Docker image.
- :material-server-network: **[Deployment](deployment.md)** — run the MCP and agent servers, Docker Compose, Caddy + Technitium.
- :material-console: **[Usage](usage.md)** — the MCP tools, the `LeanixApi` client, and the CLI.
- :material-sitemap: **[Architecture](overview.md)** — the standardized agent-package pattern and concept registry.
- :material-shield-key: **[Introspection & Filtering](introspection_and_filtering.md)** — authentication modes and dynamic toolset filtering.
- :material-tag-multiple: **[Concepts](concepts.md)** — the `CONCEPT:LIX-*` registry.

</div>

## Quick start

```bash
pip install leanix-agent
leanix-mcp                       # stdio MCP server (default transport)
```

Connect it to a LeanIX workspace:

```bash
export LEANIX_WORKSPACE=https://workspace.example.invalid
# Let the runtime supervisor inject the selected authentication material.
leanix-mcp --transport streamable-http --host 127.0.0.1 --port 8000
```

See **[Installation](installation.md)** and **[Deployment](deployment.md)** for the
full matrix (PyPI extras, Docker image, all transports, the agent server, reverse
proxy, and DNS).
