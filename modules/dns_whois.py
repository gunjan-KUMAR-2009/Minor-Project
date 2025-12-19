import dns.resolver
import whois
from colorama import Fore

def dns_lookup(domain):
    print(Fore.YELLOW + f"[+] DNS Lookup for {domain}")
    try:
        answers = dns.resolver.resolve(domain, 'A')
        for ip in answers:
            print(Fore.GREEN + f"IP: {ip}")
    except Exception as e:
        print("DNS Error:", e)

def whois_lookup(domain):
    print(Fore.YELLOW + f"[+] WHOIS Lookup for {domain}")
    try:
        info = whois.whois(domain)
        print(Fore.GREEN + f"Registrar: {info.registrar}")
        print(f"Creation Date: {info.creation_date}")
    except Exception as e:
        print("WHOIS Error:", e)

def dns_menu():
    while True:
        print("\n1. DNS Lookup")
        print("2. WHOIS Lookup")
        print("3. Exit")
        choice = input("Select: ")

        if choice == "3":
            break

        domain = input("Enter Domain: ")
        
        if not domain:
            print("Domain cannot be empty")
            continue  # skip to next iteration

        if choice == "1":
            dns_lookup(domain)
        elif choice == "2":
            whois_lookup(domain)
        else:
            print("Invalid choice")
