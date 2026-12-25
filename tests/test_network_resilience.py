import pytest

from app.network.simulators.resilience import NetworkSimulator


def test_initial_health():
    simulator = NetworkSimulator()

    assert all(
        office["status"] == "healthy"
        for office in simulator.get_summary()["offices"]
    )


def test_primary_isp_failover():
    simulator = NetworkSimulator()

    result = simulator.set_isp_status(
        "SFO", "primary", "down"
    )

    assert result["internet"]["active"] == "secondary"
    assert result["status"] == "degraded"


def test_secondary_isp_failure():
    simulator = NetworkSimulator()

    result = simulator.set_isp_status(
        "SFO", "secondary", "down"
    )

    assert result["internet"]["active"] == "primary"
    assert result["status"] == "degraded"


def test_complete_internet_outage():
    simulator = NetworkSimulator()

    simulator.set_isp_status("SFO", "primary", "down")

    result = simulator.set_isp_status(
        "SFO", "secondary", "down"
    )

    assert result["internet"]["active"] is None
    assert result["status"] == "offline"


def test_primary_isp_recovery():
    simulator = NetworkSimulator()

    simulator.set_isp_status("SFO", "primary", "down")

    result = simulator.set_isp_status(
        "SFO", "primary", "up"
    )

    assert result["internet"]["active"] == "primary"
    assert result["status"] == "healthy"


def test_initial_vpn_connectivity():
    simulator = NetworkSimulator()

    assert len(simulator.get_vpn_status()) == 3

    assert all(
        link["status"] == "up"
        for link in simulator.get_vpn_status()
    )


def test_vpn_survives_isp_failover():
    simulator = NetworkSimulator()

    simulator.set_isp_status("SFO", "primary", "down")

    assert all(
        link["status"] == "up"
        for link in simulator.get_vpn_status()
    )


def test_vpn_failure():
    simulator = NetworkSimulator()

    simulator.set_vpn_status("SFO-NYC", False)

    links = {
        link["link"]: link["status"]
        for link in simulator.get_vpn_status()
    }

    assert links["SFO-NYC"] == "down"


def test_vpn_recovery():
    simulator = NetworkSimulator()

    simulator.set_vpn_status("SFO-NYC", False)
    simulator.set_vpn_status("SFO-NYC", True)

    assert all(
        link["status"] == "up"
        for link in simulator.get_vpn_status()
    )


def test_outage_affects_vpn():
    simulator = NetworkSimulator()

    simulator.set_isp_status("SFO", "primary", "down")
    simulator.set_isp_status("SFO", "secondary", "down")

    links = {
        link["link"]: link["status"]
        for link in simulator.get_vpn_status()
    }

    assert links["SFO-NYC"] == "down"
    assert links["SFO-LON"] == "down"
    assert links["NYC-LON"] == "up"


def test_event_logging():
    simulator = NetworkSimulator()

    simulator.set_isp_status("SFO", "primary", "down")

    assert len(simulator.events) == 2


def test_invalid_provider():
    simulator = NetworkSimulator()

    with pytest.raises(ValueError):
        simulator.set_isp_status("SFO", "unknown", "down")