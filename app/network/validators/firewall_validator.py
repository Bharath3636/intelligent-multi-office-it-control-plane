VALID_ZONES = {
    "corporate", "guest", "av",
    "management", "internet", "any"
}


def build_firewall_policies():
    return [
        {
            "id": "FW001",
            "source": "corporate",
            "destination": "internet",
            "port": "443",
            "action": "allow",
        },
        {
            "id": "FW002",
            "source": "guest",
            "destination": "management",
            "port": "any",
            "action": "deny",
        },
        {
            "id": "FW003",
            "source": "guest",
            "destination": "corporate",
            "port": "any",
            "action": "deny",
        },
        {
            "id": "FW004",
            "source": "guest",
            "destination": "internet",
            "port": "443",
            "action": "allow",
        },
        {
            "id": "FW005",
            "source": "av",
            "destination": "management",
            "port": "any",
            "action": "deny",
        },
        {
            "id": "FW006",
            "source": "any",
            "destination": "any",
            "port": "any",
            "action": "deny",
        },
    ]


def validate_firewall_policies(policies):
    findings = []
    seen = {}

    def report(rule_id, issue, severity, detail):
        findings.append({
            "rule_id": rule_id,
            "issue": issue,
            "severity": severity,
            "detail": detail,
        })

    for rule in policies:
        rule_id = rule["id"]
        source = rule["source"]
        destination = rule["destination"]
        port = rule["port"]
        action = rule["action"]

        if source not in VALID_ZONES or destination not in VALID_ZONES:
            report(
                rule_id, "INVALID_ZONE", "HIGH",
                "Unknown source or destination zone."
            )

        if action not in {"allow", "deny"}:
            report(
                rule_id, "INVALID_ACTION", "HIGH",
                "Action must be allow or deny."
            )

        if action == "allow":

            if source == destination == port == "any":
                report(
                    rule_id, "ANY_ANY_ALLOW", "CRITICAL",
                    "Unrestricted network access."
                )

            if source in {"guest", "any"} and destination in {
                "corporate", "management", "av", "any"
            }:
                report(
                    rule_id, "GUEST_ISOLATION_VIOLATION",
                    "CRITICAL",
                    "Guest traffic may reach internal networks."
                )

            if source in {"internet", "any"} and destination in {
                "management", "any"
            }:
                report(
                    rule_id, "MANAGEMENT_EXPOSURE",
                    "CRITICAL",
                    "Management network may be externally exposed."
                )

        key = (source, destination, port)

        if key in seen:
            previous = seen[key]

            if previous["action"] == action:
                report(
                    rule_id, "DUPLICATE_RULE", "MEDIUM",
                    f"Duplicates rule {previous['id']}."
                )
            else:
                report(
                    rule_id, "CONFLICTING_RULE", "HIGH",
                    f"Conflicts with rule {previous['id']}."
                )
        else:
            seen[key] = rule

    if not policies or not all([
        policies[-1]["source"] == "any",
        policies[-1]["destination"] == "any",
        policies[-1]["port"] == "any",
        policies[-1]["action"] == "deny",
    ]):
        report(
            "POLICY", "MISSING_DEFAULT_DENY", "HIGH",
            "Policy must end with a default deny rule."
        )

    return {
        "status": "PASS" if not findings else "FAIL",
        "rules_checked": len(policies),
        "total_findings": len(findings),
        "findings": findings,
    }


if __name__ == "__main__":
    import json

    policies = build_firewall_policies()
    print(json.dumps(
        validate_firewall_policies(policies),
        indent=2
    ))