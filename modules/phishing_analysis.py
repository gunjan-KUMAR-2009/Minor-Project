import base64
from colorama import Fore

def decode_base64(url):
    try:
        decoded = base64.b64decode(url).decode()
        print(Fore.GREEN + f"Decoded URL: {decoded}")
    except Exception:
        print("Invalid Base64")

def phishing_menu():
    print("\n1. Base64 URL Decode")
    print("2. URL Suspicion Check")

    choice = input("Select: ")

    if choice == "1":
        data = input("Enter Base64 URL: ")
        decode_base64(data)
    elif choice == "2":
        url = input("Enter URL: ")
        if "login" in url or "verify" in url:
            print(Fore.RED + "[⚠] Suspicious Phishing URL")
        else:
            print(Fore.GREEN + "[✔] URL seems safe")
    else:
        print("Invalid choice")
