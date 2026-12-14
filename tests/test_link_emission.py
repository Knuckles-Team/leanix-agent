"""Fact sheets join the service, commitment and process links (CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R004)."""

from __future__ import annotations

from pathlib import Path

import pytest
from link_sync_support import served_edges, sync_records
from scion_sdk.ingest import load_declaration
from scion_sdk.links import get_contract, normalize_key
from scion_sdk.links.contracts import declaration_problem

from leanix_agent.link_keys import process_keys, with_link_keys

SOURCE = "leanix-factsheets"
ONTOLOGY = (
    Path(__file__).resolve().parents[1] / "leanix_agent" / "ontology" / "leanix.ttl"
).read_text(encoding="utf-8")

APPLICATION = {
    "id": "fs-app",
    "type": "Application",
    "name": "Billing Service",
    "relations": [
        {
            "node": {
                "type": "relApplicationToProcess",
                "factSheet": {
                    "id": "fs-proc",
                    "type": "Process",
                    "externalId": {"externalId": "Invoice_Approval"},
                },
            }
        },
        {
            "node": {
                "type": "relApplicationToITComponent",
                "factSheet": {"id": "fs-it", "type": "ITComponent"},
            }
        },
    ],
}


@pytest.mark.spec("CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R004")
def test_the_source_declares_the_three_edges_the_contracts_accept() -> None:
    source = load_declaration("leanix_agent").source(SOURCE)
    declared = {
        (e.contract, e.role, e.relationship, e.target_field) for e in source.edges
    }
    assert declared == {
        ("service-slo-link", "anchor", "hasLinkKey", "serviceName"),
        ("customer-commitment-link", "anchor", "hasLinkKey", "serviceName"),
        ("process-instance-link", "reference", "loadsProcess", "processKeys"),
    }
    for edge in source.edges:
        assert (
            declaration_problem(
                edge.contract, edge.role, source.record_type, edge.relationship
            )
            is None
        )
    assert "\n:loadsProcess a owl:ObjectProperty" in ONTOLOGY
    assert "rdfs:subPropertyOf core:loadsProcess" in ONTOLOGY


@pytest.mark.spec("CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R004")
def test_only_applications_carry_a_service_name_and_only_process_relations_a_process_key() -> (
    None
):
    record = with_link_keys(APPLICATION)
    assert record["serviceName"] == "Billing Service"
    assert record["processKeys"] == ["Invoice_Approval"]
    assert process_keys(APPLICATION) == ["Invoice_Approval"]
    capability = with_link_keys(
        {"id": "fs-cap", "type": "BusinessCapability", "name": "Billing"}
    )
    assert "serviceName" not in capability and "processKeys" not in capability


@pytest.mark.spec("CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R004")
async def test_an_application_mints_the_service_key_under_both_anchor_contracts() -> (
    None
):
    records = [with_link_keys(APPLICATION)]
    report, entities, relationships = await sync_records(
        "leanix_agent", SOURCE, records
    )
    assert report.state == "completed" and report.link_refusals == 0
    service = normalize_key(get_contract("service-slo-link"), "Billing Service")
    assert service == "service:billing-service"
    edges = {(r.source.id, r.relationship, r.target) for r in relationships}
    assert edges == {
        ("fs-app", "hasLinkKey", f"linkkey:service-slo-link:{service}"),
        ("fs-app", "hasLinkKey", f"linkkey:customer-commitment-link:{service}"),
        (
            "fs-app",
            "loadsProcess",
            "linkkey:process-instance-link:process:invoice_approval",
        ),
    }
    minted = {e.id for e in entities if e.node_type == "LinkKey"}
    assert minted == {target for _s, _r, target in edges}


@pytest.mark.spec("CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R004")
async def test_an_unusable_process_key_refuses_its_edge_and_keeps_the_others() -> None:
    bad = with_link_keys(
        {
            **APPLICATION,
            "relations": [
                {
                    "node": {
                        "factSheet": {
                            "id": "p",
                            "type": "Process",
                            "externalId": "not a process key!",
                        }
                    }
                }
            ],
        }
    )
    report, _entities, relationships = await sync_records("leanix_agent", SOURCE, [bad])
    assert report.state == "completed" and report.submitted == 1
    assert report.link_refusals == 1
    (sample,) = report.link_refusal_samples
    assert (sample.record_id, sample.code, sample.contract) == (
        "fs-app",
        "LINK_KEY_INVALID",
        "process-instance-link",
    )
    assert {r.relationship for r in relationships} == {"hasLinkKey"}


@pytest.mark.spec("CONN-LEANIX-AGENT-CONNECTOR-CONTENT-R004")
async def test_the_served_resources_declaration_carries_the_edges() -> None:
    edges = await served_edges("leanix_agent", "leanix-factsheets")
    assert {(e.contract, e.role, e.relationship) for e in edges} == {
        ("service-slo-link", "anchor", "hasLinkKey"),
        ("process-instance-link", "reference", "loadsProcess"),
        ("customer-commitment-link", "anchor", "hasLinkKey"),
    }
