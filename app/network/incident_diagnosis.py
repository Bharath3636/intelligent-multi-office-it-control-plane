def diagnose_incidents(summary):
    incidents = []
    offline_offices = set()

    for office in summary["offices"]:
        office_id = office["office"]
        internet = office["internet"]

        if internet["active"] is None:
            offline_offices.add(office_id)

            incidents.append({
                "office": office_id,
                "severity": "CRITICAL",
                "category": "COMPLETE_ISP_OUTAGE",
                "root_cause": "Both ISP connections are unavailable.",
                "business_impact": "Office internet and VPN connectivity unavailable.",
                "recommendations": [
                    "Check firewall WAN interfaces.",
                    "Verify ISP circuit availability.",
                    "Check power and physical connectivity.",
                    "Escalate to both ISP providers.",
                    "Validate connectivity after recovery.",
                ],
                "approval_required": True,
            })

        elif internet["primary"] == "down":
            incidents.append({
                "office": office_id,
                "severity": "HIGH",
                "category": "PRIMARY_ISP_FAILURE",
                "root_cause": "Primary ISP connection unavailable.",
                "business_impact": "Internet redundancy reduced; backup ISP active.",
                "recommendations": [
                    "Verify secondary ISP connectivity.",
                    "Check primary WAN interface.",
                    "Review firewall failover logs.",
                    "Open an ISP support ticket.",
                    "Validate VPN connectivity.",
                ],
                "approval_required": True,
            })

        elif internet["secondary"] == "down":
            incidents.append({
                "office": office_id,
                "severity": "MEDIUM",
                "category": "SECONDARY_ISP_FAILURE",
                "root_cause": "Backup ISP connection unavailable.",
                "business_impact": "Internet operational without redundancy.",
                "recommendations": [
                    "Check secondary WAN interface.",
                    "Verify backup ISP circuit.",
                    "Restore redundancy.",
                ],
                "approval_required": True,
            })

    for vpn in summary["vpn_links"]:
        if vpn["status"] != "down":
            continue

        endpoints = set(vpn["link"].split("-"))

        if endpoints.intersection(offline_offices):
            continue

        incidents.append({
            "office": vpn["link"],
            "severity": "HIGH",
            "category": "VPN_TUNNEL_FAILURE",
            "root_cause": "VPN tunnel unavailable while office internet remains active.",
            "business_impact": "Inter-office private connectivity disrupted.",
            "recommendations": [
                "Verify VPN peer reachability.",
                "Review tunnel negotiation logs.",
                "Check routing and firewall policies.",
                "Validate tunnel configuration.",
                "Restore tunnel after approval.",
            ],
            "approval_required": True,
        })

    severity_order = {
        "CRITICAL": 0,
        "HIGH": 1,
        "MEDIUM": 2,
        "LOW": 3,
    }

    incidents.sort(
        key=lambda item: severity_order[item["severity"]]
    )

    return {
        "status": "INCIDENTS_DETECTED" if incidents else "HEALTHY",
        "analysis_method": "Rule-based telemetry correlation",
        "total_incidents": len(incidents),
        "critical_incidents": sum(
            item["severity"] == "CRITICAL"
            for item in incidents
        ),
        "incidents": incidents,
    }


if __name__ == "__main__":
    import json

    from app.network.simulators.resilience import NetworkSimulator

    simulator = NetworkSimulator()

    simulator.set_isp_status("SFO", "primary", "down")
    simulator.set_isp_status("SFO", "secondary", "down")

    result = diagnose_incidents(simulator.get_summary())

    print(json.dumps(result, indent=2))