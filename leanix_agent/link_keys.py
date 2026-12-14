"""The join keys a fact sheet record carries for the shared link contracts.

An application fact sheet is a service: its name is the service key of the
``service-slo-link`` and ``customer-commitment-link`` contracts. A fact sheet
that relates to a Process fact sheet declares a dependency on that process:
the related fact sheet's external id is the process definition key of the
``process-instance-link`` contract. The contracts normalize the values; this
module only picks the raw field each edge reads.
"""

from __future__ import annotations

from typing import Any

SERVICE_NAME_FIELD = "serviceName"
PROCESS_KEYS_FIELD = "processKeys"
APPLICATION_TYPE = "Application"
PROCESS_TYPE = "Process"


def _external_id(fact_sheet: dict[str, Any]) -> str | None:
    """The external id of a related fact sheet: a string or ``{"externalId": ...}``."""
    value = fact_sheet.get("externalId")
    if isinstance(value, dict):
        value = value.get("externalId")
    return value.strip() if isinstance(value, str) and value.strip() else None


def _related_fact_sheets(record: dict[str, Any]) -> list[dict[str, Any]]:
    """The fact sheets the record's relations point at, in any supported relation shape."""
    relations = record.get("relations") or record.get("relToRequires") or []
    if isinstance(relations, dict):
        relations = relations.get("edges") or relations.get("data") or []
    related: list[dict[str, Any]] = []
    for relation in relations:
        if not isinstance(relation, dict):
            continue
        node = relation.get("node") or relation
        target = node.get("factSheet") if isinstance(node, dict) else None
        if isinstance(target, dict):
            related.append(target)
    return related


def process_keys(record: dict[str, Any]) -> list[str]:
    """The process definition keys the record declares a dependency on, in order, once each."""
    keys: list[str] = []
    for target in _related_fact_sheets(record):
        key = _external_id(target) if target.get("type") == PROCESS_TYPE else None
        if key is not None and key not in keys:
            keys.append(key)
    return keys


def with_link_keys(record: dict[str, Any]) -> dict[str, Any]:
    """``record`` plus the link-key fields it qualifies for; an unqualified record is unchanged."""
    out = dict(record)
    name = record.get("name")
    if (
        record.get("type") == APPLICATION_TYPE
        and isinstance(name, str)
        and name.strip()
    ):
        out[SERVICE_NAME_FIELD] = name
    keys = process_keys(record)
    if keys:
        out[PROCESS_KEYS_FIELD] = keys
    return out
