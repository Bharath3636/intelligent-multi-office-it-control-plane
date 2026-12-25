from math import ceil


def plan_office(employees, floors, meeting_rooms, guests=0):

    inputs = [employees, floors, meeting_rooms, guests]

    if any(type(value) is not int for value in inputs):
        raise ValueError("Inputs must be integers.")

    if employees < 1 or floors < 1:
        raise ValueError("Employees and floors must be positive.")

    if meeting_rooms < 0 or guests < 0:
        raise ValueError("Meeting rooms and guests cannot be negative.")

    growth_factor = 1.25

    planned_employees = ceil(employees * growth_factor)
    planned_guests = ceil(guests * growth_factor)

    wireless_clients = planned_employees * 2 + planned_guests

    access_points = max(
        floors * 2,
        ceil(wireless_clients / 30)
    )

    wired_ports = (
        planned_employees
        + meeting_rooms * 3
        + access_points
    )

    switches = max(floors, ceil(wired_ports / 40))

    bandwidth_mbps = max(
        500,
        ceil(planned_employees * 5 / 100) * 100
    )

    return {
        "employees": employees,
        "planned_employee_capacity": planned_employees,
        "floors": floors,
        "meeting_rooms": meeting_rooms,
        "planned_guest_capacity": planned_guests,
        "estimated_wireless_clients": wireless_clients,
        "equipment": {
            "firewalls": 2,
            "48_port_managed_switches": switches,
            "wireless_access_points": access_points,
            "isp_connections": 2,
            "conference_room_av_kits": meeting_rooms,
        },
        "network_requirements": {
            "estimated_wired_ports": wired_ports,
            "primary_isp_mbps": bandwidth_mbps,
            "secondary_isp_mbps": bandwidth_mbps,
            "vlans": [
                "Corporate",
                "Guest",
                "Conference AV",
                "Management",
            ],
            "vpn_required": True,
            "guest_isolation_required": True,
        },
        "deployment_checklist": [
            "Complete physical and wireless site survey",
            "Confirm ISP availability and circuit diversity",
            "Validate IP addressing and subnet capacity",
            "Confirm switch PoE budget and uplink capacity",
            "Configure VLAN segmentation",
            "Configure firewall security policies",
            "Configure site-to-site VPN",
            "Test primary and secondary ISP failover",
            "Validate wireless coverage",
            "Test conference room connectivity",
            "Configure infrastructure monitoring",
            "Complete security acceptance testing",
            "Document network topology and configurations",
        ],
        "assumptions": {
            "growth_headroom_percent": 25,
            "wireless_clients_per_employee": 2,
            "target_clients_per_access_point": 30,
            "usable_ports_per_switch": 40,
            "bandwidth_mbps_per_employee": 5,
            "requires_site_survey": True,
        },
    }


if __name__ == "__main__":
    import json

    result = plan_office(
        employees=150,
        floors=2,
        meeting_rooms=8,
        guests=50,
    )

    print(json.dumps(result, indent=2))