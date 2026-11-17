import json
from pathlib import Path

from config.ransomware.shared.graph_contract import (
    has_valid_asset_references,
    is_valid_edge_type,
)
from config.ransomware.shared.identifier_contract import (
    IdentifierType,
    is_valid_identifier,
)
from config.ransomware.shared.protected_node_contract import (
    is_read_only_access,
    is_valid_protected_node_type,
)
from config.ransomware.shared.zone_contract import is_valid_zone


ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "apps/ml-services/config/ransomware"
OUTPUT = Path(__file__).with_name("graph_integrity_report.json")

checks = []
summary = {}


def record(name, passed, details=None):
    checks.append({
        "check": name,
        "status": "PASS" if passed else "FAIL",
        "details": details or {},
    })


for sector in ("energy", "petrochemical"):
    assets_data = json.loads(
        (CONFIG / sector / "assets.json").read_text(encoding="utf-8")
    )
    edges_data = json.loads(
        (CONFIG / sector / "graph_edges.json").read_text(encoding="utf-8")
    )
    nodes_data = json.loads(
        (CONFIG / sector / "protected_nodes.json").read_text(encoding="utf-8")
    )

    assets = assets_data["assets"]
    edges = edges_data["edges"]
    nodes = nodes_data["nodes"]

    asset_ids = [a["asset_id"] for a in assets]
    asset_set = set(asset_ids)
    edge_ids = [e["dependency_id"] for e in edges]
    node_ids = [n["node_id"] for n in nodes]
    node_dependency_ids = [n["dependency_id"] for n in nodes]

    metadata_ok = all(
        data.get("sector") == sector
        for data in (assets_data, edges_data, nodes_data)
    )
    record(f"{sector}_sector_metadata", metadata_ok)

    identifiers_ok = (
        len(asset_ids) == len(set(asset_ids))
        and len(edge_ids) == len(set(edge_ids))
        and len(node_ids) == len(set(node_ids))
        and len(node_dependency_ids) == len(set(node_dependency_ids))
        and all(
            is_valid_identifier(a["asset_id"], IdentifierType.ASSET)
            and is_valid_identifier(a["site_id"], IdentifierType.SITE)
            and a["site_id"].startswith(f"{sector}-")
            for a in assets
        )
        and all(
            is_valid_identifier(e["dependency_id"], IdentifierType.DEPENDENCY)
            for e in edges
        )
        and all(
            is_valid_identifier(n["dependency_id"], IdentifierType.DEPENDENCY)
            for n in nodes
        )
    )
    record(f"{sector}_canonical_identifiers_and_uniqueness", identifiers_ok)

    zones_ok = all(
        is_valid_zone(a["zone"]) for a in assets
    )
    record(f"{sector}_asset_zones", zones_ok)

    references_ok = all(
        has_valid_asset_references(edge, asset_set) for edge in edges
    )
    record(f"{sector}_graph_references_resolve", references_ok)

    edge_types_ok = all(
        is_valid_edge_type(edge["edge_type"]) for edge in edges
    )
    record(f"{sector}_edge_types", edge_types_ok)

    orphan_assets = sorted(
        asset_set
        - {
            endpoint
            for edge in edges
            for endpoint in (edge["source_id"], edge["target_id"])
        }
    )
    record(
        f"{sector}_no_orphan_assets",
        not orphan_assets,
        {"orphan_assets": orphan_assets},
    )

    protected_ok = all(
        is_valid_protected_node_type(n["node_type"])
        and is_read_only_access(n["access_mode"])
        and n["protected_boundary"] is True
        and n["node_id"].startswith(f"{sector}-")
        for n in nodes
    )
    record(f"{sector}_protected_nodes_read_only_and_bounded", protected_ok)

    zones = {a["asset_id"]: a["zone"] for a in assets}
    boundary_ok = all(
        not (
            zones[edge["source_id"]] == "enterprise_it"
            and zones[edge["target_id"]] == "protection_safety"
        )
        for edge in edges
    )
    record(f"{sector}_no_direct_enterprise_to_protection_edge", boundary_ok)

    summary[sector] = {
        "asset_count": len(assets),
        "edge_count": len(edges),
        "protected_node_count": len(nodes),
        "orphan_count": len(orphan_assets),
        "unknown_reference_count": sum(
            not has_valid_asset_references(edge, asset_set)
            for edge in edges
        ),
    }

    if sector == "energy":
        endpoint_present = any(a["asset_type"] == "endpoint" for a in assets)
        record(
            "energy_required_endpoint_category",
            endpoint_present,
            {"endpoint_present": endpoint_present},
        )

failed = sum(c["status"] == "FAIL" for c in checks)

report = {
    "report": "RW-STAGE2-GRAPH-INTEGRITY",
    "scope": ["energy", "petrochemical"],
    "summary": summary,
    "checks_passed": len(checks) - failed,
    "checks_failed": failed,
    "overall_status": "PASS" if failed == 0 else "FAIL",
    "checks": checks,
    "limitations": [
        "This report validates current canonical configuration files.",
        "It does not replace deliberate-failure tests or prove every Stage 2 exit-gate requirement.",
    ],
}

OUTPUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(f"Report: {OUTPUT}")
print(f"Status: {report['overall_status']}")
print(f"Passed: {report['checks_passed']}")
print(f"Failed: {report['checks_failed']}")
