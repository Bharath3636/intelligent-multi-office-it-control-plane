import streamlit as st
import pandas as pd

from app.network.topology import build_topology
from app.network.validators.vlan_validator import validate_topology
from app.network.validators.firewall_validator import (
    build_firewall_policies,
    validate_firewall_policies,
)
from app.network.simulators.resilience import NetworkSimulator
from app.network.office_planner import plan_office
from app.network.incident_diagnosis import diagnose_incidents


st.set_page_config(
    page_title="Multi-Office IT Control Plane",
    page_icon="🌐",
    layout="wide",
)

if "simulator" not in st.session_state:
    st.session_state.simulator = NetworkSimulator()

simulator = st.session_state.simulator

st.title("Intelligent Multi-Office IT Control Plane")
st.caption("Infrastructure | Reliability | Security | Automation")
st.info("Simulated enterprise network environment")

page = st.sidebar.radio(
    "Navigation",
    [
        "Operations Overview",
        "Network Topology",
        "Security Validation",
        "Incident Simulator",
        "Incident Diagnosis",
        "Office Expansion Planner",
        "Event Logs",
    ],
)

if st.sidebar.button("Reset Simulation"):
    st.session_state.simulator = NetworkSimulator()
    st.rerun()

summary = simulator.get_summary()
diagnosis = diagnose_incidents(summary)


if page == "Operations Overview":

    st.header("Global Infrastructure Overview")

    healthy = sum(
        office["status"] == "healthy"
        for office in summary["offices"]
    )

    active_vpns = sum(
        link["status"] == "up"
        for link in summary["vpn_links"]
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Global Offices", 3)
    c2.metric("Healthy Offices", f"{healthy}/3")
    c3.metric("Active VPNs", f"{active_vpns}/3")
    c4.metric("Active Incidents", diagnosis["total_incidents"])

    st.subheader("Office Connectivity")

    for column, office in zip(
        st.columns(3), summary["offices"]
    ):
        with column:
            st.subheader(office["office"])

            if office["status"] == "healthy":
                st.success("Healthy")
            elif office["status"] == "degraded":
                st.warning("Degraded")
            else:
                st.error("Offline")

            st.write("Primary ISP:", office["internet"]["primary"])
            st.write("Secondary ISP:", office["internet"]["secondary"])
            st.write("Active ISP:", office["internet"]["active"])

    st.subheader("VPN Connectivity")
    st.dataframe(
        pd.DataFrame(summary["vpn_links"]),
        use_container_width=True,
        hide_index=True,
    )


elif page == "Network Topology":

    st.header("Multi-Office Network Architecture")

    offices = build_topology()

    st.graphviz_chart("""
        graph Network {
            SFO [label="San Francisco"];
            NYC [label="New York"];
            LON [label="London"];

            SFO -- NYC [label="VPN"];
            SFO -- LON [label="VPN"];
            NYC -- LON [label="VPN"];
        }
    """)

    for office in offices:
        with st.expander(office["name"]):
            st.subheader("VLAN Configuration")
            st.dataframe(
                pd.DataFrame(office["vlans"]),
                hide_index=True,
                use_container_width=True,
            )

            st.subheader("Network Devices")
            st.dataframe(
                pd.DataFrame(office["devices"]),
                hide_index=True,
                use_container_width=True,
            )


elif page == "Security Validation":

    st.header("Network Security Validation")

    offices = build_topology()
    policies = build_firewall_policies()

    inject_fault = st.checkbox(
        "Inject overlapping subnet configuration"
    )

    if inject_fault:
        offices[1]["vlans"][0]["subnet"] = "10.10.10.0/24"

    insecure_rule = st.checkbox(
        "Inject insecure firewall rule"
    )

    if insecure_rule:
        policies.insert(0, {
            "id": "DEMO001",
            "source": "guest",
            "destination": "management",
            "port": "any",
            "action": "allow",
        })

    vlan_result = validate_topology(offices)
    firewall_result = validate_firewall_policies(policies)

    c1, c2 = st.columns(2)

    with c1:
        st.subheader("VLAN Validation")
        st.metric("Status", vlan_result["status"])
        st.metric("Findings", vlan_result["total_findings"])
        st.json(vlan_result)

    with c2:
        st.subheader("Firewall Validation")
        st.metric("Status", firewall_result["status"])
        st.metric("Findings", firewall_result["total_findings"])
        st.json(firewall_result)

    st.subheader("Firewall Policies")
    st.dataframe(
        pd.DataFrame(policies),
        hide_index=True,
        use_container_width=True,
    )


elif page == "Incident Simulator":

    st.header("Infrastructure Incident Simulator")

    office = st.selectbox(
        "Select Office",
        ["SFO", "NYC", "LON"],
    )

    provider = st.selectbox(
        "ISP Provider",
        ["primary", "secondary"],
    )

    c1, c2 = st.columns(2)

    if c1.button("Simulate ISP Failure"):
        simulator.set_isp_status(office, provider, "down")
        st.rerun()

    if c2.button("Restore ISP"):
        simulator.set_isp_status(office, provider, "up")
        st.rerun()

    st.json(simulator.get_office_status(office))

    st.divider()

    link = st.selectbox(
        "VPN Tunnel",
        list(simulator.vpn_links),
    )

    c3, c4 = st.columns(2)

    if c3.button("Simulate VPN Failure"):
        simulator.set_vpn_status(link, False)
        st.rerun()

    if c4.button("Restore VPN"):
        simulator.set_vpn_status(link, True)
        st.rerun()

    st.dataframe(
        pd.DataFrame(simulator.get_vpn_status()),
        hide_index=True,
        use_container_width=True,
    )


elif page == "Incident Diagnosis":

    st.header("Intelligent Incident Diagnosis")
    st.caption("Deterministic telemetry correlation engine")

    if not diagnosis["incidents"]:
        st.success("No active incidents detected.")

    for incident in diagnosis["incidents"]:

        with st.container(border=True):

            st.subheader(
                f"{incident['office']} | {incident['category']}"
            )

            st.write("Severity:", incident["severity"])
            st.write("Likely cause:", incident["root_cause"])
            st.write("Business impact:", incident["business_impact"])

            st.markdown("**Recommended remediation**")

            for step in incident["recommendations"]:
                st.write("•", step)

            st.warning("Human approval required before remediation.")


elif page == "Office Expansion Planner":

    st.header("Intelligent Office Expansion Planner")

    c1, c2 = st.columns(2)

    employees = c1.number_input(
        "Employees", 1, 5000, 150
    )

    floors = c2.number_input(
        "Floors", 1, 50, 2
    )

    rooms = c1.number_input(
        "Meeting Rooms", 0, 500, 8
    )

    guests = c2.number_input(
        "Guest Capacity", 0, 5000, 50
    )

    result = plan_office(employees, floors, rooms, guests)

    equipment = result["equipment"]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Planned Employees",
        result["planned_employee_capacity"],
    )

    c2.metric(
        "Access Points",
        equipment["wireless_access_points"],
    )

    c3.metric(
        "Managed Switches",
        equipment["48_port_managed_switches"],
    )

    c4.metric(
        "ISP Capacity",
        f"{result['network_requirements']['primary_isp_mbps']} Mbps",
    )

    st.subheader("Equipment Requirements")
    st.json(equipment)

    st.subheader("Network Requirements")
    st.json(result["network_requirements"])

    st.subheader("Deployment Checklist")

    for index, item in enumerate(result["deployment_checklist"]):
        st.checkbox(item, key=f"checklist_{index}")

    st.warning("Preliminary estimates. Physical site survey required.")


elif page == "Event Logs":

    st.header("Infrastructure Event Logs")

    if summary["events"]:
        st.dataframe(
            pd.DataFrame(summary["events"]),
            hide_index=True,
            use_container_width=True,
        )
    else:
        st.info("No infrastructure events recorded.")