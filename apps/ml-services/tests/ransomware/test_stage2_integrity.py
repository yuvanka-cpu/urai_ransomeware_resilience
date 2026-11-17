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


REPOSITORY_ROOT = Path(__file__).resolve().parents[4]
CONFIG_ROOT = (
    REPOSITORY_ROOT
    / "apps"
    / "ml-services"
    / "config"
    / "ransomware"
)

def load_json(sector, filename):
    path = CONFIG_ROOT / sector / filename
    return json.loads(path.read_text(encoding="utf-8"))

def test_all_assets_have_valid_zones_and_sector_site_membership():
    for sector in ("energy", "petrochemical"):
        assets = load_json(sector, "assets.json")["assets"]

        for asset in assets:
            assert asset["asset_id"].startswith(f"{sector}-")
            assert asset["site_id"].startswith(f"{sector}-")
            assert is_valid_zone(asset["zone"])


def test_all_graph_edges_resolve_to_canonical_assets():
    for sector in ("energy", "petrochemical"):
        assets = load_json(sector, "assets.json")["assets"]
        edges = load_json(sector, "graph_edges.json")["edges"]

        asset_ids = {asset["asset_id"] for asset in assets}

        for edge in edges:
            assert has_valid_asset_references(edge, asset_ids)
            assert is_valid_edge_type(edge["edge_type"])


def test_no_cross_sector_or_orphan_graph_references():
    energy_assets = {
        asset["asset_id"]
        for asset in load_json("energy", "assets.json")["assets"]
    }
    petrochemical_assets = {
        asset["asset_id"]
        for asset in load_json("petrochemical", "assets.json")["assets"]
    }

    for sector, own_assets, foreign_assets in (
        ("energy", energy_assets, petrochemical_assets),
        ("petrochemical", petrochemical_assets, energy_assets),
    ):
        edges = load_json(sector, "graph_edges.json")["edges"]

        for edge in edges:
            assert edge["source_id"] in own_assets
            assert edge["target_id"] in own_assets
            assert edge["source_id"] not in foreign_assets
            assert edge["target_id"] not in foreign_assets


def test_protected_nodes_remain_read_only_and_explicitly_bounded():
    for sector in ("energy", "petrochemical"):
        nodes = load_json(sector, "protected_nodes.json")["nodes"]

        for node in nodes:
            assert node["dependency_id"].startswith(f"{sector}-")
            assert node["node_id"].startswith(f"{sector}-")
            assert is_valid_protected_node_type(node["node_type"])
            assert is_read_only_access(node["access_mode"])
            assert node["protected_boundary"] is True


def test_no_enterprise_it_edge_directly_targets_protection_safety():
    for sector in ("energy", "petrochemical"):
        assets = load_json(sector, "assets.json")["assets"]
        edges = load_json(sector, "graph_edges.json")["edges"]

        zones = {
            asset["asset_id"]: asset["zone"]
            for asset in assets
        }

        for edge in edges:
            source_zone = zones[edge["source_id"]]
            target_zone = zones[edge["target_id"]]

            if source_zone == "enterprise_it":
                assert target_zone != "protection_safety"


def test_stage2_config_sector_metadata_and_identifiers_are_valid():
    for sector in ("energy", "petrochemical"):
        assets_config = load_json(sector, "assets.json")
        edges_config = load_json(sector, "graph_edges.json")
        protected_config = load_json(sector, "protected_nodes.json")

        assert assets_config["sector"] == sector
        assert edges_config["sector"] == sector
        assert protected_config["sector"] == sector

        assets = assets_config["assets"]
        edges = edges_config["edges"]
        nodes = protected_config["nodes"]

        asset_ids = [asset["asset_id"] for asset in assets]
        edge_ids = [edge["dependency_id"] for edge in edges]
        protected_dependency_ids = [
            node["dependency_id"] for node in nodes
        ]
        protected_node_ids = [node["node_id"] for node in nodes]

        assert len(asset_ids) == len(set(asset_ids))
        assert len(edge_ids) == len(set(edge_ids))
        assert len(protected_dependency_ids) == len(set(protected_dependency_ids))
        assert len(protected_node_ids) == len(set(protected_node_ids))


def test_protected_node_inventory_has_only_read_only_contract_fields():
    expected_fields = {
        "dependency_id",
        "node_id",
        "node_type",
        "access_mode",
        "protected_boundary",
    }
    expected_types = {
        "relay",
        "rtu",
        "ied",
        "plc",
        "sis",
        "esd",
        "interlock",
        "safety_controller",
    }

    for sector in ("energy", "petrochemical"):
        nodes = load_json(sector, "protected_nodes.json")["nodes"]

        assert {node["node_type"] for node in nodes} == expected_types

        for node in nodes:
            assert set(node) == expected_fields
            assert node["access_mode"] == "read_only"
            assert node["protected_boundary"] is True


def test_actual_stage2_inventory_identifiers_follow_canonical_contract():
    for sector in ("energy", "petrochemical"):
        assets = load_json(sector, "assets.json")["assets"]
        edges = load_json(sector, "graph_edges.json")["edges"]
        protected_nodes = load_json(sector, "protected_nodes.json")["nodes"]

        for asset in assets:
            assert is_valid_identifier(
                asset["asset_id"], IdentifierType.ASSET
            ), asset["asset_id"]
            assert is_valid_identifier(
                asset["site_id"], IdentifierType.SITE
            ), asset["site_id"]

        for edge in edges:
            assert is_valid_identifier(
                edge["dependency_id"], IdentifierType.DEPENDENCY
            ), edge["dependency_id"]

        for node in protected_nodes:
            assert is_valid_identifier(
                node["dependency_id"], IdentifierType.DEPENDENCY
            ), node["dependency_id"]


def test_energy_inventory_includes_required_endpoint_asset():
    assets = load_json("energy", "assets.json")["assets"]

    endpoint_assets = [
        asset for asset in assets
        if asset["asset_type"] == "endpoint"
    ]

    assert endpoint_assets, "Energy inventory must include an endpoint asset"

    for asset in endpoint_assets:
        assert asset["zone"] == "enterprise_it"
        assert is_valid_identifier(
            asset["asset_id"], IdentifierType.ASSET
        )


def test_graph_contract_rejects_unsupported_edge_types():
    assert not is_valid_edge_type("unknown_edge")
    assert not is_valid_edge_type("direct_write")
    assert not is_valid_edge_type("")


def test_protected_node_contract_rejects_write_access():
    assert not is_read_only_access("write")
    assert not is_read_only_access("read_write")
    assert not is_read_only_access("admin")


def test_service_and_account_identifier_contracts():
    valid_services = [
        "energy-blr01-svc-identity",
        "petrochemical-mng01-svc-backup",
    ]
    valid_accounts = [
        "energy-blr01-acct-admin-001",
        "petrochemical-mng01-acct-vendor-001",
    ]

    for identifier in valid_services:
        assert is_valid_identifier(identifier, IdentifierType.SERVICE)

    for identifier in valid_accounts:
        assert is_valid_identifier(identifier, IdentifierType.ACCOUNT)

    assert len(valid_services) == len(set(valid_services))
    assert len(valid_accounts) == len(set(valid_accounts))

    assert not is_valid_identifier(
        "energy-blr01-service-identity", IdentifierType.SERVICE
    )
    assert not is_valid_identifier(
        "energy-blr01-acct-admin", IdentifierType.ACCOUNT
    )


def test_graph_integrity_rejects_unknown_asset_reference():
    assets = {"energy-blr01-asset-identity-001"}
    edge = {
        "source_id": "energy-blr01-asset-identity-001",
        "target_id": "energy-blr01-asset-does-not-exist-001",
        "edge_type": "identity_trust",
    }

    assert is_valid_edge_type(edge["edge_type"])
    assert not has_valid_asset_references(edge, assets)


def test_graph_contract_validates_asset_references():
    canonical_ids = {
        "energy-blr01-asset-identity-001",
        "energy-blr01-asset-endpoint-001",
    }

    valid_edge = {
        "source_id": "energy-blr01-asset-identity-001",
        "target_id": "energy-blr01-asset-endpoint-001",
    }
    unknown_source = {
        "source_id": "energy-blr01-asset-missing-001",
        "target_id": "energy-blr01-asset-endpoint-001",
    }
    unknown_target = {
        "source_id": "energy-blr01-asset-identity-001",
        "target_id": "energy-blr01-asset-missing-001",
    }

    assert has_valid_asset_references(valid_edge, canonical_ids)
    assert not has_valid_asset_references(unknown_source, canonical_ids)
    assert not has_valid_asset_references(unknown_target, canonical_ids)
