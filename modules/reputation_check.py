import requests
from colorama import Fore
from config.api_keys import VIRUSTOTAL_API_KEY, ABUSEIPDB_API_KEY

#            VIRUSTOTAL 
def vt_ip_reputation(ip):
    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip}"
    headers = {"x-apikey": VIRUSTOTAL_API_KEY}

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        stats = data["data"]["attributes"]["last_analysis_stats"]
        print(Fore.GREEN + f"VirusTotal Results for {ip}")
        print(stats)
    else:
        print(Fore.RED + "VirusTotal API error")

def vt_domain_reputation(domain):
    url = f"https://www.virustotal.com/api/v3/domains/{domain}"
    headers = {"x-apikey": VIRUSTOTAL_API_KEY}

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        stats = data["data"]["attributes"]["last_analysis_stats"]
        print(Fore.GREEN + f"VirusTotal Results for {domain}")
        print(stats)
    else:
        print(Fore.RED + "VirusTotal API error")

#               ABUSEIPDB 
def abuseipdb_check(ip):
    url = "https://api.abuseipdb.com/api/v2/check"
    headers = {
        "Key": ABUSEIPDB_API_KEY,
        "Accept": "application/json"
    }
    params = {"ipAddress": ip, "maxAgeInDays": 90}

    response = requests.get(url, headers=headers, params=params)
    if response.status_code == 200:
        data = response.json()["data"]
        print(Fore.YELLOW + f"Abuse Confidence Score: {data['abuseConfidenceScore']}%")
        print(f"Total Reports: {data['totalReports']}")
    else:
        print(Fore.RED + "AbuseIPDB API error")

#                   MENU 
def reputation_menu():
    print("\n1. IP Reputation Check")
    print("2. Domain Reputation Check")

    choice = input("Select: ")

    if choice == "1":
        ip = input("Enter IP: ")
        vt_ip_reputation(ip)
        abuseipdb_check(ip)

    elif choice == "2":
        domain = input("Enter Domain: ")
        vt_domain_reputation(domain)

    else:
        print("Invalid choice")
