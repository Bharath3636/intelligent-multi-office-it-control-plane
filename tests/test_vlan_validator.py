from app.network.topology import build_topology
from app.network.validators.vlan_validator import validate_topology


def has_issue(result, issue):
    return any(
        finding["issue"] == issue
        for finding in result["findings"]
    )


def test_valid_topology():
    result = validate_topology(build_topology())
    assert result["status"] == "PASS"
    assert result["total_findings"] == 0


def test_subnet_overlap():
    offices = build_topology()
    offices[1]["vlans"][0]["subnet"] = "10.10.10.0/24"

    result = validate_topology(offices)
    assert has_issue(result, "SUBNET_OVERLAP")


def test_invalid_gateway():
    offices = build_topology()
    offices[0]["vlans"][0]["gateway"] = "192.168.1.1"

    result = validate_topology(offices)
    assert has_issue(result, "INVALID_GATEWAY")


def test_duplicate_vlan():
    offices = build_topology()
    offices[0]["vlans"].append(
        offices[0]["vlans"][0].copy()
    )

    result = validate_topology(offices)
    assert has_issue(result, "DUPLICATE_VLAN")


def test_missing_vlan():
    offices = build_topology()
    offices[0]["vlans"].pop()

    result = validate_topology(offices)
    assert has_issue(result, "MISSING_VLAN")


def test_invalid_subnet():
    offices = build_topology()
    offices[0]["vlans"][0]["subnet"] = "10.999.10.0/24"

    result = validate_topology(offices)
    assert has_issue(result, "INVALID_SUBNET")


def test_invalid_vlan_id():
    offices = build_topology()
    offices[0]["vlans"][0]["vlan_id"] = 5000

    result = validate_topology(offices)
    assert has_issue(result, "INVALID_VLAN_ID")


def test_broadcast_gateway():
    offices = build_topology()
    offices[0]["vlans"][0]["gateway"] = "10.10.10.255"

    result = validate_topology(offices)
    assert has_issue(result, "INVALID_GATEWAY")