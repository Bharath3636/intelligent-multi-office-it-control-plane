from app.network.incident_diagnosis import diagnose_incidents
from app.network.simulators.resilience import NetworkSimulator


def test_healthy_network():
    simulator = NetworkSimulator()

    result = diagnose_incidents(simulator.get_summary())

    assert result["status"] == "HEALTHY"
    assert result["total_incidents"] == 0


def test_primary_isp_diagnosis():
    simulator = NetworkSimulator()
    simulator.set_isp_status("SFO", "primary", "down")

    result = diagnose_incidents(simulator.get_summary())

    assert result["incidents"][0]["category"] == "PRIMARY_ISP_FAILURE"


def test_secondary_isp_diagnosis():
    simulator = NetworkSimulator()
    simulator.set_isp_status("SFO", "secondary", "down")

    result = diagnose_incidents(simulator.get_summary())

    assert result["incidents"][0]["category"] == "SECONDARY_ISP_FAILURE"


def test_complete_outage():
    simulator = NetworkSimulator()
    simulator.set_isp_status("SFO", "primary", "down")
    simulator.set_isp_status("SFO", "secondary", "down")

    result = diagnose_incidents(simulator.get_summary())

    assert result["critical_incidents"] == 1
    assert result["incidents"][0]["category"] == "COMPLETE_ISP_OUTAGE"


def test_duplicate_alert_suppression():
    simulator = NetworkSimulator()
    simulator.set_isp_status("SFO", "primary", "down")
    simulator.set_isp_status("SFO", "secondary", "down")

    result = diagnose_incidents(simulator.get_summary())

    assert result["total_incidents"] == 1


def test_independent_vpn_failure():
    simulator = NetworkSimulator()
    simulator.set_vpn_status("SFO-NYC", False)

    result = diagnose_incidents(simulator.get_summary())

    assert result["incidents"][0]["category"] == "VPN_TUNNEL_FAILURE"


def test_human_approval():
    simulator = NetworkSimulator()
    simulator.set_isp_status("SFO", "primary", "down")

    result = diagnose_incidents(simulator.get_summary())

    assert result["incidents"][0]["approval_required"] is True


def test_incident_recovery():
    simulator = NetworkSimulator()
    simulator.set_isp_status("SFO", "primary", "down")
    simulator.set_isp_status("SFO", "primary", "up")

    result = diagnose_incidents(simulator.get_summary())

    assert result["status"] == "HEALTHY"


def test_severity_prioritization():
    simulator = NetworkSimulator()

    simulator.set_isp_status("NYC", "secondary", "down")
    simulator.set_isp_status("SFO", "primary", "down")
    simulator.set_isp_status("SFO", "secondary", "down")

    result = diagnose_incidents(simulator.get_summary())

    assert result["incidents"][0]["severity"] == "CRITICAL"
    assert result["incidents"][1]["severity"] == "MEDIUM"


def test_remediation_recommendations():
    simulator = NetworkSimulator()
    simulator.set_vpn_status("SFO-NYC", False)

    result = diagnose_incidents(simulator.get_summary())

    assert len(result["incidents"][0]["recommendations"]) > 0