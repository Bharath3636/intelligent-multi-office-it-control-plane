from itertools import combinations

from app.network.topology import build_topology


class NetworkSimulator:

    def __init__(self):
        self.offices = {
            office["office_id"]: office
            for office in build_topology()
        }

        self.events = []

        self.vpn_links = {
            f"{first}-{second}": True
            for first, second in combinations(self.offices, 2)
        }

    def log_event(self, office_id, event, severity):
        self.events.append({
            "office": office_id,
            "event": event,
            "severity": severity,
        })

    def set_isp_status(self, office_id, provider, status):

        if provider not in {"primary", "secondary"}:
            raise ValueError("Invalid ISP provider")

        if status not in {"up", "down"}:
            raise ValueError("Invalid ISP status")

        office = self.offices[office_id]
        internet = office["internet"]

        previous = internet["active"]
        internet[provider] = status

        if internet["primary"] == "up":
            internet["active"] = "primary"
        elif internet["secondary"] == "up":
            internet["active"] = "secondary"
        else:
            internet["active"] = None

        self.log_event(
            office_id,
            f"{provider.upper()} ISP is {status.upper()}",
            "INFO" if status == "up" else "HIGH",
        )

        if previous != internet["active"]:
            self.log_event(
                office_id,
                f"Active ISP changed to {internet['active']}",
                "HIGH" if internet["active"] is None else "INFO",
            )

        self.update_office_health(office_id)

        return self.get_office_status(office_id)

    def update_office_health(self, office_id):
        office = self.offices[office_id]
        internet = office["internet"]

        if internet["active"] is None:
            office["status"] = "offline"
        elif (
            internet["primary"] == "down"
            or internet["secondary"] == "down"
        ):
            office["status"] = "degraded"
        else:
            office["status"] = "healthy"

    def get_office_status(self, office_id):
        office = self.offices[office_id]

        return {
            "office": office_id,
            "status": office["status"],
            "internet": office["internet"].copy(),
        }

    def set_vpn_status(self, link_id, enabled):
        if link_id not in self.vpn_links:
            raise ValueError("Unknown VPN link")

        self.vpn_links[link_id] = enabled

        self.log_event(
            link_id,
            "VPN restored" if enabled else "VPN failure",
            "INFO" if enabled else "HIGH",
        )

    def get_vpn_status(self):
        results = []

        for link_id, enabled in self.vpn_links.items():
            first, second = link_id.split("-")

            first_online = (
                self.offices[first]["internet"]["active"]
                is not None
            )

            second_online = (
                self.offices[second]["internet"]["active"]
                is not None
            )

            connected = enabled and first_online and second_online

            results.append({
                "link": link_id,
                "status": "up" if connected else "down",
            })

        return results

    def get_summary(self):
        return {
            "offices": [
                self.get_office_status(office_id)
                for office_id in self.offices
            ],
            "vpn_links": self.get_vpn_status(),
            "events": self.events.copy(),
        }


if __name__ == "__main__":
    import json

    simulator = NetworkSimulator()

    print("SCENARIO: San Francisco primary ISP failure")

    simulator.set_isp_status("SFO", "primary", "down")

    print(json.dumps(
        simulator.get_summary(),
        indent=2
    ))