from ipaddress import ip_network, ip_address
from itertools import combinations

REQUIRED_VLANS = {10, 20, 30, 40}


def validate_topology(offices):
    findings = []
    networks = []

    def report(office, issue, detail):
        findings.append({
            "office": office,
            "severity": "HIGH",
            "issue": issue,
            "detail": detail,
        })

    for office in offices:
        office_id = office["office_id"]
        seen_vlans = set()

        for vlan in office["vlans"]:
            vlan_id = vlan["vlan_id"]

            if vlan_id in seen_vlans:
                report(
                    office_id,
                    "DUPLICATE_VLAN",
                    f"VLAN {vlan_id} is duplicated."
                )

            seen_vlans.add(vlan_id)

            if not isinstance(vlan_id, int) or not 1 <= vlan_id <= 4094:
                report(
                    office_id,
                    "INVALID_VLAN_ID",
                    f"Invalid VLAN ID: {vlan_id}"
                )

            try:
                network = ip_network(vlan["subnet"], strict=True)

                if network.version != 4:
                    raise ValueError("Only IPv4 is supported.")

            except ValueError:
                report(
                    office_id,
                    "INVALID_SUBNET",
                    f"Invalid subnet: {vlan['subnet']}"
                )
                continue

            networks.append((office_id, vlan_id, network))

            try:
                gateway = ip_address(vlan["gateway"])

                if (
                    gateway not in network
                    or gateway == network.network_address
                    or gateway == network.broadcast_address
                ):
                    raise ValueError("Gateway is not a usable host.")

            except ValueError:
                report(
                    office_id,
                    "INVALID_GATEWAY",
                    f"VLAN {vlan_id}: {vlan['gateway']}"
                )

        missing = REQUIRED_VLANS - seen_vlans

        if missing:
            report(
                office_id,
                "MISSING_VLAN",
                f"Missing required VLANs: {sorted(missing)}"
            )

    for first, second in combinations(networks, 2):
        office_a, vlan_a, network_a = first
        office_b, vlan_b, network_b = second

        if network_a.overlaps(network_b):
            report(
                office_a,
                "SUBNET_OVERLAP",
                f"{office_a} VLAN {vlan_a} ({network_a}) "
                f"overlaps {office_b} VLAN {vlan_b} ({network_b})"
            )

    return {
        "status": "PASS" if not findings else "FAIL",
        "offices_checked": len(offices),
        "subnets_checked": len(networks),
        "total_findings": len(findings),
        "findings": findings,
    }


if __name__ == "__main__":
    import json
    from app.network.topology import build_topology

    result = validate_topology(build_topology())
    print(json.dumps(result, indent=2))