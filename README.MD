SOC Security Automation Tool

# Overview

The SOC Security Automation Tool is a Python-based command-line application designed to assist Security Operations Center (SOC) analysts in automating the investigation and validation of Indicators of Compromise (IOCs).
It reduces manual effort during incident response, phishing analysis, and threat intelligence enrichment by integrating multiple security checks into a single tool.

# Objectives

Automate IOC validation (IP, Domain, URL)

Speed up SOC Tier-1 / Tier-2 investigations

Enrich alerts using threat-intelligence APIs

Provide a modular, extensible SOC automation framework

# Features

-- IOC Reputation Analysis --

        IP reputation check

        Domain reputation check

-- Threat Intelligence Integration --

        VirusTotal

        AbuseIPDB

--DNS Lookup (A record resolution)

--WHOIS Lookup (Domain registration details)

--Basic Phishing URL Analysis

--CLI-based interactive menu

# Modular Python architecture

 -- Technologies Used

Python 3.9+

REST APIs

requests

dnspython

python-whois

colorama

cryptography (future use for encrypted secrets)

📂 Project Structure
soc/
│
├── main.py
├── requirements.txt
├── README.md
│
├── config/
│   └── api_keys.py
│
├── modules/
│   ├── reputation_check.py
│   ├── dns_whois.py
│   └── phishing_analysis.py

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/gunjan-KUMAR-2009/Minor-Project.git
cd soc

2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

🔑 API Configuration

Edit the file:

config/api_keys.py


Add your API keys:

VIRUSTOTAL_API_KEY = "your_virustotal_api_key"
ABUSEIPDB_API_KEY = "your_abuseipdb_api_key"


⚠️ Do not commit API keys to GitHub.

▶️ Running the Tool
python main.py

📋 Menu Options
1. IOC Reputation Check
2. DNS / WHOIS Lookup
3. Phishing Analysis
4. Exit

🧠 Example Use Cases

SOC alert enrichment

Phishing email investigation

Suspicious IP/domain triage

Incident response support

Cybersecurity portfolio project

🔐 Security Considerations

API keys should be stored securely

Use environment variables or encryption for production

Run inside Docker for isolation if needed

📌 Future Enhancements

Bulk IOC scanning (CSV upload)

IOC risk scoring engine

Encrypted API key storage

Logging and report generation

Docker Compose / SIEM integration

Automated alert correlation



Author

Gunjan Kumar
Cybersecurity | SOC | Incident Response