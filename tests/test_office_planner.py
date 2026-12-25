import pytest

from app.network.office_planner import plan_office


def test_employee_growth_capacity():
    result = plan_office(150, 2, 8, 50)
    assert result["planned_employee_capacity"] == 188


def test_guest_growth_capacity():
    result = plan_office(150, 2, 8, 50)
    assert result["planned_guest_capacity"] == 63


def test_wireless_capacity():
    result = plan_office(150, 2, 8, 50)
    assert result["equipment"]["wireless_access_points"] == 15


def test_switch_capacity():
    result = plan_office(150, 2, 8, 50)
    assert result["equipment"]["48_port_managed_switches"] == 6


def test_redundant_infrastructure():
    result = plan_office(150, 2, 8, 50)
    assert result["equipment"]["firewalls"] == 2
    assert result["equipment"]["isp_connections"] == 2


def test_bandwidth_capacity():
    result = plan_office(150, 2, 8, 50)
    assert result["network_requirements"]["primary_isp_mbps"] == 1000


def test_minimum_bandwidth():
    result = plan_office(10, 1, 1)
    assert result["network_requirements"]["primary_isp_mbps"] == 500


def test_invalid_employee_count():
    with pytest.raises(ValueError):
        plan_office(0, 2, 8)


def test_invalid_floor_count():
    with pytest.raises(ValueError):
        plan_office(150, 0, 8)


def test_invalid_guest_count():
    with pytest.raises(ValueError):
        plan_office(150, 2, 8, -1)


def test_deployment_checklist():
    result = plan_office(150, 2, 8, 50)
    assert len(result["deployment_checklist"]) == 13


def test_site_survey_required():
    result = plan_office(150, 2, 8, 50)
    assert result["assumptions"]["requires_site_survey"] is True