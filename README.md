\# Intelligent Multi-Office IT Control Plane



!\[Python](https://img.shields.io/badge/Python-3.13-blue)

!\[Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)

!\[Tests](https://img.shields.io/badge/Tests-62%20Passed-brightgreen)

!\[Infrastructure](https://img.shields.io/badge/Infrastructure-Automation-orange)



An interactive enterprise IT infrastructure simulation platform designed to demonstrate network engineering, infrastructure reliability, security validation, incident diagnosis and operational automation.



\## Global Operations Overview



!\[Operations Overview](docs/screenshots/overview.png)



\## Key Capabilities



\- Multi-office infrastructure management across San Francisco, New York and London.

\- Automated VLAN, subnet and gateway validation.

\- Firewall security policy validation.

\- Dual-ISP failover and recovery simulation.

\- Site-to-site VPN connectivity monitoring.

\- Rule-based incident correlation and root-cause diagnosis.

\- Office expansion and infrastructure capacity planning.

\- Interactive infrastructure event logs.



\## System Architecture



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

| Global Offices | 3 |

| VLANs | 12 |

| Network Devices | 12 |

| ISP Connections | 6 |

| VPN Connections | 3 |

| Dashboard Modules | 7 |

| Passing Local Tests | 62 |



\## 1. Multi-Office Network Topology



Visualize network infrastructure across three geographically distributed offices, including firewalls, switches, wireless access points, VLANs and VPN connectivity.



!\[Network Topology](docs/screenshots/topology.png)



\### Network Segmentation



| VLAN | Purpose | San Francisco | New York | London |

|---|---|---|---|---|

| 10 | Corporate | 10.10.10.0/24 | 10.20.10.0/24 | 10.30.10.0/24 |

| 20 | Guest | 10.10.20.0/24 | 10.20.20.0/24 | 10.30.20.0/24 |

| 30 | Conference AV | 10.10.30.0/24 | 10.20.30.0/24 | 10.30.30.0/24 |

| 40 | Management | 10.10.40.0/24 | 10.20.40.0/24 | 10.30.40.0/24 |



\## 2. Network Security Validation



Automatically identify infrastructure configuration risks.



\- Overlapping network subnets.

\- Duplicate VLAN identifiers.

\- Invalid gateway configurations.

\- Missing required network segments.

\- Insecure firewall policies.

\- Guest network isolation violations.

\- Missing default-deny firewall policies.



!\[Security Validation](docs/screenshots/security.png)



\## 3. ISP Failover and VPN Resilience



Simulate infrastructure failures and observe their operational impact.



\- Primary ISP failure.

\- Automatic secondary ISP selection.

\- Complete office connectivity outage.

\- ISP recovery.

\- VPN tunnel failure and restoration.

\- Dependent connectivity failures.



!\[ISP Failover](docs/screenshots/failover.png)



\## 4. Intelligent Incident Diagnosis



A deterministic incident correlation engine identifies infrastructure failures and generates actionable recommendations.



\- Root-cause identification.

\- Incident severity classification.

\- Business impact assessment.

\- Dependent incident suppression.

\- Recommended remediation steps.

\- Human approval requirements.



!\[Incident Diagnosis](docs/screenshots/diagnosis.png)



\## 5. Office Expansion Planner



Generate preliminary infrastructure requirements for new office deployments.



The planning engine considers:



\- Employee headcount.

\- Number of floors.

\- Meeting rooms.

\- Guest capacity.

\- Future workforce growth.

\- Wireless access point requirements.

\- Network switch requirements.

\- Firewall redundancy.

\- Internet bandwidth.

\- Conference room AV equipment.

\- Deployment acceptance checklist.



!\[Office Expansion Planner](docs/screenshots/office-planner.png)



\## 6. Infrastructure Event Logs



Maintain visibility into simulated infrastructure events, including ISP failures, connectivity restoration and VPN status changes.



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python | Infrastructure automation |

| Streamlit | Interactive operations dashboard |

| Pandas | Data processing and visualization |

| FastAPI | Existing application foundation |

| SQLAlchemy | Existing database foundation |

| Pytest | Automated testing |

| GitHub Actions | Continuous integration |

| Mermaid | Architecture visualization |



The networking dashboard uses Python modules directly. FastAPI and SQLAlchemy support the existing application foundation.



\## Project Structure



```text

intelligent-multi-office-it-control-plane/

&#x20;   .github/

&#x20;       workflows/

&#x20;           ci.yml

&#x20;   .streamlit/

&#x20;       config.toml

&#x20;   app/

&#x20;       api/

&#x20;       core/

&#x20;       models/

&#x20;       network/

&#x20;           topology.py

&#x20;           incident\_diagnosis.py

&#x20;           office\_planner.py

&#x20;           validators/

&#x20;               vlan\_validator.py

&#x20;               firewall\_validator.py

&#x20;           simulators/

&#x20;               resilience.py

&#x20;   dashboard/

&#x20;       network\_dashboard.py

&#x20;   docs/

&#x20;       screenshots/

&#x20;   tests/

&#x20;   requirements.txt

&#x20;   README.md

```



\## Getting Started



\### Prerequisites



\- Python 3.13

\- Git

\- pip



\### Clone the Repository



```bash

git clone https://github.com/Bharath3636/intelligent-multi-office-it-control-plane.git

cd intelligent-multi-office-it-control-plane

```



\### Create a Virtual Environment



```bash

python -m venv .venv

```



Windows CMD:



```cmd

.venv\\Scripts\\activate

```



Linux or macOS:



```bash

source .venv/bin/activate

```



\### Install Dependencies



```bash

python -m pip install -r requirements.txt

```



\### Launch the Dashboard



```bash

python -m streamlit run dashboard/network\_dashboard.py

```



Open the local Streamlit application at:



http://localhost:8501



\## Automated Testing



```bash

python -m pytest -q

```



\### Local Test Results



| Test Module | Passing Tests |

|---|---:|

| Application Health | 4 |

| Network Topology | 6 |

| VLAN Validation | 8 |

| Firewall Validation | 10 |

| Network Resilience | 12 |

| Office Expansion Planner | 12 |

| Incident Diagnosis | 10 |

| Total | 62 |



Latest local validation: 62 passed, 0 failed.



\## Continuous Integration



GitHub Actions is configured to execute automated validation and testing whenever changes are pushed or pull requests are submitted.



!\[CI Status](https://github.com/Bharath3636/intelligent-multi-office-it-control-plane/actions/workflows/ci.yml/badge.svg)



\## Security and Design Principles



\- Network segmentation.

\- Default-deny firewall policies.

\- Guest network isolation.

\- Infrastructure redundancy.

\- Configuration validation.

\- Operational visibility.

\- Human-in-the-loop remediation.

\- Reproducible infrastructure planning.



\## Project Limitations



This project is a portfolio simulation, not a production network management system.



\- All network infrastructure and telemetry are simulated.

\- No production network devices are accessed.

\- No real employee information is used.

\- Incident diagnosis uses deterministic rules rather than an LLM.

\- Firewall validation is simplified and vendor-neutral.

\- Failover behavior does not model real routing convergence times.

\- Equipment estimates require physical site surveys.

\- Remediation recommendations require human review.

\- Actual network deployments require additional validation.



\## Future Enhancements



\- Containerlab and FRRouting network emulation.

\- Network configuration drift detection.

\- Vendor-specific configuration validation.

\- Infrastructure change approval workflows.

\- LLM-assisted incident investigation.

\- Real-time infrastructure monitoring integrations.



\## Author



\### Bharath Reddy Musirika



Enterprise IT | Cloud Infrastructure | Network Automation | Infrastructure Reliability



Microsoft Certified Azure Administrator Associate



AWS Certified Cloud Practitioner



GitHub: https://github.com/Bharath3636

