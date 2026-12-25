from app.network.validators.firewall_validator import (
    build_firewall_policies,
    validate_firewall_policies,
)


def has_issue(result, issue):
    return any(
        item["issue"] == issue
        for item in result["findings"]
    )


def check_rule(source, destination, port="any", action="allow"):
    policies = build_firewall_policies()

    policies.insert(0, {
        "id": "TEST001",
        "source": source,
        "destination": destination,
        "port": port,
        "action": action,
    })

    return validate_firewall_policies(policies)


def test_secure_baseline():
    result = validate_firewall_policies(
        build_firewall_policies()
    )
    assert result["status"] == "PASS"


def test_any_any_allow():
    result = check_rule("any", "any")
    assert has_issue(result, "ANY_ANY_ALLOW")


def test_guest_management_access():
    result = check_rule("guest", "management")
    assert has_issue(result, "GUEST_ISOLATION_VIOLATION")


def test_guest_corporate_access():
    result = check_rule("guest", "corporate")
    assert has_issue(result, "GUEST_ISOLATION_VIOLATION")


def test_management_exposure():
    result = check_rule("internet", "management")
    assert has_issue(result, "MANAGEMENT_EXPOSURE")


def test_duplicate_rule():
    result = check_rule("corporate", "internet", "443")
    assert has_issue(result, "DUPLICATE_RULE")


def test_conflicting_rule():
    result = check_rule("guest", "management")
    assert has_issue(result, "CONFLICTING_RULE")


def test_missing_default_deny():
    policies = build_firewall_policies()
    policies.pop()

    result = validate_firewall_policies(policies)
    assert has_issue(result, "MISSING_DEFAULT_DENY")


def test_invalid_zone():
    result = check_rule("unknown", "internet")
    assert has_issue(result, "INVALID_ZONE")


def test_invalid_action():
    result = check_rule(
        "corporate", "internet", "443", "unknown"
    )
    assert has_issue(result, "INVALID_ACTION")