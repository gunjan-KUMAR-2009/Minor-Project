
from colorama import Fore, Style
from modules.reputation_check import reputation_menu
from modules.dns_whois import dns_menu
from modules.phishing_analysis import phishing_menu

def main_menu():
    while True:
        print(Fore.CYAN + "\n=== SOC Security Automation Tool ===")
        print("1. IOC Reputation Check")
        print("2. DNS / WHOIS Lookup")
        print("3. Phishing Analysis")
        print("4. Exit" + Style.RESET_ALL)

        choice = input("Select option: ")

        if choice == "1":
            reputation_menu()

        elif choice == "2":
            dns_menu()

        elif choice == "3":
            phishing_menu()

        elif choice == "4":
            print(Fore.YELLOW + "Exiting SOC Automation Tool...")
            break

        else:
            print(Fore.RED + "Invalid choice, try again.")

if __name__ == "__main__":
    main_menu()
