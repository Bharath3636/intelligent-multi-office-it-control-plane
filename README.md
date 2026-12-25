\# Intelligent Multi-Office IT Control Plane



An interactive enterprise IT infrastructure simulation platform

designed to demonstrate network engineering, infrastructure

reliability, security validation and operational automation.



\## Key Capabilities



\- Multi-office infrastructure management across San Francisco,

&#x20; New York and London.

\- Automated VLAN, subnet and gateway validation.

\- Firewall security policy validation.

\- Dual-ISP failover and recovery simulation.

\- Site-to-site VPN connectivity monitoring.

\- Rule-based incident correlation and root-cause diagnosis.

\- Office expansion and infrastructure capacity planning.

\- Interactive infrastructure event logs.



\## Architecture



```mermaid

graph TD

&#x20;   UI\[Streamlit Dashboard]

&#x20;   UI --> NET\[Network Topology]

&#x20;   UI --> SEC\[Security Validation]

&#x20;   UI --> SIM\[Resilience Simulator]

&#x20;   UI --> RCA\[Incident Diagnosis]

&#x20;   UI --> PLAN\[Office Expansion Planner]



&#x20;   NET --> SFO\[San Francisco]

&#x20;   NET --> NYC\[New York]

&#x20;   NET --> LON\[London]



&#x20;   SIM --> ISP\[Dual ISP Failover]

&#x20;   SIM --> VPN\[Site-to-Site VPN]

&#x20;   SIM --> LOG\[Event Logs]



&#x20;   SIM --> RCA

```



\## Infrastructure Overview



| Component | Quantity |

|---|---:|

| Simulated offices | 3 |

| VLANs | 12 |

| Network devices | 12 |

| ISP connections | 6 |

| VPN connections | 3 |

| Dashboard modules | 7 |

| Passing automated tests | 62 |



\## Network Segmentation



| VLAN | Purpose | San Francisco | New York | London |

|---|---|---|---|---|

| 10 | Corporate | 10.10.10.0/24 | 10.20.10.0/24 | 10.30.10.0/24 |

| 20 | Guest | 10.10.20.0/24 | 10.20.20.0/24 | 10.30.20.0/24 |

| 30 | Conference AV | 10.10.30.0/24 | 10.20.30.0/24 | 10.30.30.0/24 |

| 40 | Management | 10.10.40.0/24 | 10.20.40.0/24 | 10.30.40.0/24 |



\## Demonstration Scenarios



\### ISP Failover



Simulate a primary ISP failure and observe automatic selection

of the secondary ISP while maintaining simulated VPN connectivity.



\### Network Security Validation



Inject overlapping subnets and insecure firewall policies to

demonstrate automated configuration risk detection.



\### Incident Diagnosis



Correlate ISP outages with dependent VPN failures, suppress

duplicate incidents and generate remediation recommendations.



\### Office Expansion Planning



Estimate network equipment, wireless capacity, bandwidth,

redundancy requirements and deployment acceptance checks.



\## Technology Stack



\- Python

\- Streamlit

\- Pandas

\- FastAPI

\- SQLAlchemy

\- Pytest

\- Git

\- Mermaid



The networking dashboard uses Python modules directly.

FastAPI and SQLAlchemy support the existing application foundation.



\## Getting Started



Create a virtual environment and install dependencies:



```bash

python -m venv .venv

python -m pip install -r requirements.txt

```



Activate the virtual environment before installing dependencies

when using an isolated Python environment.



Launch the dashboard:



```bash

python -m streamlit run dashboard/network\_dashboard.py

```



\## Automated Testing



```bash

python -m pytest -q

```



Latest local validation: 62 passed, 0 failed.



\## Screenshots



\### Global Operations Overview

!\[Overview](docs/screenshots/overview.png)



\### Multi-Office Network Topology

!\[Topology](docs/screenshots/topology.png)



\### Network Security Validation

!\[Security](docs/screenshots/security.png)



\### ISP Failover Simulation

!\[Failover](docs/screenshots/failover.png)



\### Intelligent Incident Diagnosis

!\[Diagnosis](docs/screenshots/diagnosis.png)



\### Office Expansion Planner

!\[Planner](docs/screenshots/office-planner.png)

\## Author



Bharath Reddy Musirika



Enterprise IT | Cloud Infrastructure | Network Automation |

Infrastructure Reliability

