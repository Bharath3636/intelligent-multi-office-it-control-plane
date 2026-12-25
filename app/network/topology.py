from ipaddress import ip_network

VLAN_DEFINITIONS = {
    10: "Corporate",
    20: "Guest",
    30: "Conference AV",
    40: "Management",
}

OFFICE_DEFINITIONS = {
    "SFO": {"name": "San Francisco", "prefix": "10.10"},
    "NYC": {"name": "New York", "prefix": "10.20"},
    "LON": {"name": "London", "prefix": "10.30"},
}


def build_topology():
    offices = []

    for office_id, config in OFFICE_DEFINITIONS.items():
        vlans = []

        for vlan_id, purpose in VLAN_DEFINITIONS.items():
            subnet = f"{config['prefix']}.{vlan_id}.0/24"
            network = ip_network(subnet)

            vlans.append({
                "vlan_id": vlan_id,
                "purpose": purpose,
                "subnet": subnet,
                "gateway": str(network.network_address + 1),
                "usable_hosts": network.num_addresses - 2,
            })

        offices.append({
            "office_id": office_id,
            "name": config["name"],
            "status": "healthy",
            "vlans": vlans,
            "devices": [
                {"id": f"{office_id}-FW01", "type": "firewall", "status": "up"},
                {"id": f"{office_id}-SW01", "type": "switch", "status": "up"},
                {"id": f"{office_id}-AP01", "type": "access_point", "status": "up"},
                {"id": f"{office_id}-AP02", "type": "access_point", "status": "up"},
            ],
            "internet": {
                "primary": "up",
                "secondary": "up",
                "active": "primary",
            },
        })

    return offices


if __name__ == "__main__":
    import json

    print(json.dumps(build_topology(), indent=2))