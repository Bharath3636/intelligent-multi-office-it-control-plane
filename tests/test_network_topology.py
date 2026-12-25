from ipaddress import ip_network
from itertools import combinations

from app.network.topology import build_topology


def test_three_offices():
    assert len(build_topology()) == 3


def test_four_vlans_per_office():
    for office in build_topology():
        assert len(office["vlans"]) == 4


def test_no_overlapping_subnets():
    networks = [
        ip_network(vlan["subnet"])
        for office in build_topology()
        for vlan in office["vlans"]
    ]

    for first, second in combinations(networks, 2):
        assert not first.overlaps(second)


def test_valid_gateways():
    for office in build_topology():
        for vlan in office["vlans"]:
            network = ip_network(vlan["subnet"])
            assert vlan["gateway"] == str(
                network.network_address + 1
            )


def test_redundant_internet():
    for office in build_topology():
        assert office["internet"]["primary"] == "up"
        assert office["internet"]["secondary"] == "up"


def test_unique_device_ids():
    devices = [
        device["id"]
        for office in build_topology()
        for device in office["devices"]
    ]

    assert len(devices) == len(set(devices))