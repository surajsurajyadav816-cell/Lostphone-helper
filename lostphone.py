import phonenumbers
from phonenumbers import carrier, geocoder
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

# Function to save output to report.txt
def save_report(data):
    with open("report.txt", "a") as f:
        f.write(data + "\n")

# Function to get phone number info
def phone_info():
    number = input(Fore.CYAN + "Enter phone number with country code (e.g. +91xxxxxxxxxx): ")
    try:
        phone = phonenumbers.parse(number)
        info = (
            f"--- Phone Metadata ---\n"
            f"Valid: {phonenumbers.is_valid_number(phone)}\n"
            f"Country: {geocoder.description_for_number(phone, 'en')}\n"
            f"Carrier: {carrier.name_for_number(phone, 'en')}\n"
            f"International Format: {phonenumbers.format_number(phone, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}\n"
            "-----------------------"
        )
        print(Fore.GREEN + info)
        save_report(info)
    except:
        print(Fore.RED + "Invalid number format")

# Function to show Find My Device guide
def find_my_device():
    guide = (
        "--- Find My Device Guide ---\n"
        "1. Open: https://www.google.com/android/find\n"
        "2. Login with SAME Gmail used in lost phone\n"
        "3. Ring / Lock / Erase options available\n"
    )
    print(Fore.YELLOW + guide)
    save_report(guide)

# Function to show IMEI/CEIR guide
def ceir_guide():
    guide = (
        "--- IMEI / CEIR Guide (India) ---\n"
        "1. Find IMEI (box / bill / Google account)\n"
        "2. Visit CEIR portal\n"
        "3. Submit lost phone request\n"
    )
    print(Fore.MAGENTA + guide)
    save_report(guide)

# Function to show emergency checklist
def emergency_steps():
    checklist = (
        "--- Emergency Checklist ---\n"
        "[ ] SIM block\n"
        "[ ] Duplicate SIM\n"
        "[ ] Secure Google account\n"
        "[ ] Check bank apps\n"
        "[ ] FIR / online complaint\n"
    )
    print(Fore.BLUE + checklist)
    save_report(checklist)

# Main menu loop
while True:
    print(Fore.CYAN + """
==== LostPhone-Helper v2 ====
1. Phone Number Info
2. Find My Device Guide
3. IMEI / CEIR Guide
4. Emergency Checklist
5. Exit
""")
    choice = input(Fore.CYAN + "Choose option: ")

    if choice == "1":
        phone_info()
    elif choice == "2":
        find_my_device()
    elif choice == "3":
        ceir_guide()
    elif choice == "4":
        emergency_steps()
    elif choice == "5":
        print(Fore.GREEN + "Tool closed. Stay safe.")
        break
    else:
        print(Fore.RED + "Invalid choice")
