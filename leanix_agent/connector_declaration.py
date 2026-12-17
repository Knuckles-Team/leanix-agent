"""What LeanIX provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)

from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Read and change a LeanIX enterprise architecture workspace: fact sheets and the data model, "
        "integrations, surveys, reports and administration."
    ),
    asks=(
        "List the applications in LeanIX that have no owner and show their lifecycle phase.",
        "Which fact sheets does the Payments application depend on, and what would retiring it affect?",
        "Which integrations ran last night and did any of them report warnings?",
    ),
    example=ProfileExample(
        tool="leanix_get_factsheets",
        arguments={},
        text="Returns a page of fact sheets from the workspace; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Fact sheets and data model",
            can_do="Read and edit fact sheets, relations, views, exports and the data model through the core workspace interface.",
            tools=("leanix_get_*", "leanix_leanix_pathfinder_*", "leanix_discover_meta_model"),
        ),
        ProfilePurpose(
            purpose="GraphQL and raw requests",
            can_do="Run a GraphQL query or upload, read the GraphQL schema, or send any request to a LeanIX service.",
            tools=("leanix_graphql", "leanix_graphql_*", "leanix_rest_api", "leanix_request_api"),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load fact sheets and the workspace data model into the knowledge graph as typed nodes.",
            tools=(
                "leanix_ingest_factsheets",
                "leanix_source_factsheets",
                "leanix_generate_instance_ontology",
                "leanix_sync_instance_to_graph",
            ),
        ),
        ProfilePurpose(
            purpose="Workspaces, users and tokens",
            can_do="Administer workspaces, users, technical users and API tokens.",
            tools=("leanix_leanix_mtm_*",),
        ),
        ProfilePurpose(
            purpose="Integrations",
            can_do="Configure and run data synchronisations with outside systems and read their runs and results.",
            tools=("leanix_leanix_integration_*",),
        ),
        ProfilePurpose(
            purpose="Discovery",
            can_do="Read and manage discovered software and cloud services, and their links to fact sheets.",
            tools=("leanix_leanix_discovery_*",),
        ),
        ProfilePurpose(
            purpose="Reference catalog",
            can_do="Search the LeanIX reference catalog and link your fact sheets to its entries.",
            tools=("leanix_leanix_reference_*",),
        ),
        ProfilePurpose(
            purpose="Navigation and collections",
            can_do="Organise folders, collections and favourites in the workspace navigation.",
            tools=("leanix_leanix_navigation_*",),
        ),
        ProfilePurpose(
            purpose="Surveys",
            can_do="Create surveys, send them to recipients and read the answers.",
            tools=("leanix_leanix_poll_*", "leanix_leanix_survey_*"),
        ),
        ProfilePurpose(
            purpose="Reports and metrics",
            can_do="Manage charts, KPIs and the data points behind them.",
            tools=("leanix_leanix_metrics_*",),
        ),
        ProfilePurpose(
            purpose="Documents and files",
            can_do="Create documents and templates, and store files, logos and avatars.",
            tools=("leanix_leanix_documents_*", "leanix_leanix_storage_*"),
        ),
        ProfilePurpose(
            purpose="Webhooks",
            can_do="Manage webhook subscriptions and custom events, and read their deliveries.",
            tools=("leanix_leanix_webhooks_*",),
        ),
        ProfilePurpose(
            purpose="Technology discovery",
            can_do="Read and manage tech stacks, libraries and microservice manifests.",
            tools=("leanix_leanix_technology_*",),
        ),
        ProfilePurpose(
            purpose="Managed scripts",
            can_do="Manage managed code execution: its configurations, secrets and execution logs.",
            tools=("leanix_leanix_managed_*",),
        ),
        ProfilePurpose(
            purpose="Automations",
            can_do="Manage automation templates, scripts and instances.",
            tools=("leanix_leanix_automations_*",),
        ),
        ProfilePurpose(
            purpose="Synchronisation log",
            can_do="Read and write the items and triggers of synchronisation runs.",
            tools=("leanix_leanix_synclog_*",),
        ),
        ProfilePurpose(
            purpose="To-dos",
            can_do="Create, assign, accept and reject to-dos, including ones that import applications.",
            tools=("leanix_leanix_todo_*",),
        ),
        ProfilePurpose(
            purpose="Transformations",
            can_do="Define and run transformations and their custom impacts.",
            tools=("leanix_leanix_transformations_*",),
        ),
        ProfilePurpose(
            purpose="AI inventory builder",
            can_do="Manage and read the pipelines that build an application inventory with AI suggestions.",
            tools=("leanix_leanix_ai_*",),
        ),
        ProfilePurpose(
            purpose="Cost management connector",
            can_do="Configure the Apptio connector and read its runs, results and warnings.",
            tools=("leanix_leanix_apptio_*",),
        ),
        ProfilePurpose(
            purpose="Data quality",
            can_do="Read data quality recommendations and the data model, and send feedback on them.",
            tools=("leanix_leanix_inventory_*",),
        ),
        ProfilePurpose(
            purpose="Obsolescence impacts",
            can_do="Compute and read the impact of obsolete components on fact sheets.",
            tools=("leanix_leanix_impacts_*",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="LEANIX_WORKSPACE",
            required=True,
            meaning="Base URL of your LeanIX workspace.",
            example="https://example.leanix.net",
        ),
        ProfileSetting(
            name="LEANIX_AUTH_METHOD",
            required=False,
            meaning="How to sign in: technical, browser, token or api_token.",
            example="technical",
        ),
        ProfileSetting(
            name="LEANIX_API_TOKEN",
            required=False,
            meaning="API token for signing in; use it, or a technical user, or a browser login. LEANIX_TOKEN is read as an alternative.",
            example="your-api-token",
        ),
        ProfileSetting(
            name="LEANIX_TECHNICAL_USER",
            required=False,
            meaning="Client id of a technical user, for the technical sign-in method.",
            example="your-client-id",
        ),
        ProfileSetting(
            name="LEANIX_TECHNICAL_USER_PASSWORD",
            required=False,
            meaning="Client secret of that technical user.",
            example="your-client-secret",
        ),
        ProfileSetting(
            name="LEANIX_BROWSER_LOGIN",
            required=False,
            meaning="Set to true to sign in through your browser instead of a token.",
            example="true",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="LeanIX",
    dashboard=DashboardCard(widget_type="leanix", name="LeanIX", category="Business", icon="layout-grid", env_prefix="LEANIX"),
    profile=PROFILE,
)
