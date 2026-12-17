# CONN-LEANIX-AGENT — Test specification

Governing spec: [spec.md](spec.md).

| Requirement | Level | Proving test |
|---|---|---|
| `CONN-LEANIX-AGENT-R001` | Unit | `tests/test_per_operation_tools_cover_routers.py` rows R001.1 to R001.6 pass. |
| `CONN-LEANIX-AGENT-R001.1` | Unit | `tests/test_per_operation_tools_cover_routers.py::test_router_inventory_is_complete` must pass. |
| `CONN-LEANIX-AGENT-R001.2` | Unit | `tests/test_per_operation_tools_cover_routers.py::test_every_old_router_operation_id_has_a_tool` must pass. |
| `CONN-LEANIX-AGENT-R001.3` | Unit | `tests/test_per_operation_tools_cover_routers.py::test_no_router_tool_remains_as_an_action_dispatcher` must pass. |
| `CONN-LEANIX-AGENT-R001.4` | Unit | `tests/test_per_operation_tools_cover_routers.py::test_sdk_floor_is_declared_for_the_split_surface` must pass. |
| `CONN-LEANIX-AGENT-R001.5` | Integration | `tests/test_per_operation_tools_cover_routers.py::test_client_lists_every_operation_tool_through_the_real_server` must reach that call. |
| `CONN-LEANIX-AGENT-R001.6` | Integration | `tests/test_per_operation_tools_cover_routers.py::test_client_lists_every_operation_tool_through_the_real_server` must pass. |
| `CONN-LEANIX-AGENT-R002` | Unit | `tests/test_leanix_gql.py::TestGraphQLDelegation` must pass. |

The tests run against the production server object. They need no vendor requests.

## Row test entries

- `CONN-LEANIX-AGENT-R003`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-LEANIX-AGENT-R003` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-LEANIX-AGENT-R003` (the bound test fails when the installed scion-sdk leaves a declared range) |
