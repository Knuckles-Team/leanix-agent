# CONN-LEANIX-AGENT-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.business.leanix-agent — leanix-agent

Owner: leanix-agent. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `leanix-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## Cross-connector use cases

### CQ-1 — Which service level targets and dashboards observe each registered application?

Classes: `FactSheet` here, `CmdbBusinessService` from `servicenow-api`, `Dashboard` from `grafana-mcp`.

- Join keys: the service key `service:<name>` of the `service-slo-link` contract, read from the application fact sheet name.
- OWL: the anchor edge `hasLinkKey` and the reference edge of the observing connector meet at one key node; the engine derives `observesService` over it, and every range is a declared core class.
- SHACL: a key node carries one `contract` and one `key`; an application fact sheet has at most one service key per contract.
- UQL: match each application fact sheet with its key node and return the dashboards and monitors that reference the same node.

### CQ-2 — Which customer commitments cover each registered application?

Classes: `FactSheet` here, `CmdbBusinessService` from `servicenow-api`, `Contract` from `salesforce-agent`.

- Join keys: the service key `service:<name>` of the `customer-commitment-link` contract.
- OWL: `hasLinkKey` on the fact sheet and the reference relationship `commitsService` on the contract meet at one key node; the engine derives `coversService`.
- SHACL: a commitment names one service key; a fact sheet name with no letter or digit carries no key.
- UQL: match the application fact sheet's key node and return the contracts and accounts that reference it.

### CQ-3 — Which deployed processes does an application depend on?

Classes: `FactSheet` and `ITComponent` here, `BusinessProcess` from `camunda-mcp`, `ApplicationService` from `archimate-mcp`.

- Join keys: the process key `process:<definition key>` of the `process-instance-link` contract, read from the external id of a related Process fact sheet.
- OWL: the reference edge `loadsProcess` points at the key node the process-side anchors also point at; the engine derives the core `loadsProcess`.
- SHACL: a process key is lower-case and carries no whitespace; a fact sheet lists each process key once.
- UQL: match the fact sheet's `loadsProcess` key node and return the process definitions and model elements anchored on it.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `leanix-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.
2. **Given** the connector is configured, **When** the behaviour of row `CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R002` (declare access contracts for the competency reads of leanix-agent) is exercised, **Then** declare access contracts for the competency reads of leanix-agent.

### Edge Cases

- If `CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.
- If `CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R002` is not met, its proving test fails: declare access contracts for the competency reads of leanix-agent.

## Requirements

- **FR-001**: Default content. Rows: `CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R001`.
- **FR-002**: Declare access contracts for the competency reads of leanix-agent. Rows: `CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R002`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R001`.
- **SC-002**: Declare access contracts for the competency reads of leanix-agent. Rows: `CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R002`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |

Cross-repo ID: PIPE-PAGES-R071 (pipelines' video hosting rule — the release-asset publication of CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R006; it resolves against pipelines' main when its hosting PR merges).
