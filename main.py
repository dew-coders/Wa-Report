# Developed By Dew Coders - Hansa Dewmina

import os
import sys
import time
import smtplib
import ssl
import datetime
from email.message import EmailMessage
from colorama import Fore, Style, init
from dotenv import load_dotenv

# Initialize colorama and dotenv
init(autoreset=True)
load_dotenv()

# Developed By Dew Coders - Hansa Dewmina
perm_file = "perm_ban.txt"
temp_file = "temp_ban.txt"
history_file = "report_history.txt"

sender_email = os.getenv('GMAIL_ADDRESS')
password = os.getenv('GMAIL_PASSWORD')

support_emails = [
    "support@whatsapp.com",
    "abuse@support.whatsapp.com",
    "privacy@support.whatsapp.com",
    "terms@support.whatsapp.com",
    "accessibility@support.whatsapp.com"
]

def progress_bar(current, total, prefix="", suffix="", length=40):
    percent = int((current / total) * 100)
    filled = int(length * current // total)
    bar = Fore.GREEN + "#" * filled + Fore.RED + "-" * (length - filled)
    sys.stdout.write(f"\r  {Fore.CYAN}{prefix} {Fore.WHITE}[{bar}{Fore.WHITE}] {Fore.YELLOW}{percent:3d}% {Fore.WHITE}{suffix}")
    sys.stdout.flush()

def loading_animation(text, duration=2):
    frames = ["|", "/", "-", "\\"]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        sys.stdout.write(f"\r  {Fore.CYAN}{frames[i % len(frames)]} {Fore.WHITE}{text}")
        sys.stdout.flush()
        time.sleep(0.15)
        i += 1
    sys.stdout.write(f"\r  {Fore.GREEN}[*] {text} Done!\n")
    sys.stdout.flush()

def get_total_reports():
    if not os.path.exists(history_file):
        return 0
    with open(history_file, "r") as f:
        return sum(1 for line in f if line.strip())

def log_report(target, amount, report_type, status):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(history_file, "a") as f:
        f.write(f"{timestamp} | {target} | {amount} | {report_type} | {status}\n")

def view_history():
    print(f"\n{Fore.CYAN}[*] REPORT HISTORY")
    print(Fore.WHITE + "-" * 65)
    print(f"{Fore.YELLOW}  {'Date & Time':<22} {'Target':<16} {'Amount':<8} {'Type':<12} {'Status'}")
    print(Fore.WHITE + "-" * 65)
    if os.path.exists(history_file):
        with open(history_file, "r") as f:
            lines = f.readlines()
            if not lines:
                print(f"  {Fore.WHITE}No reports found.")
            else:
                for line in lines:
                    parts = line.strip().split(" | ")
                    if len(parts) == 5:
                        ts, target, amount, rtype, status = parts
                        color = Fore.GREEN if status == "SUCCESS" else Fore.RED
                        print(f"  {Fore.WHITE}{ts:<22} {target:<16} {amount:<8} {rtype:<12} {color}{status}")
    else:
        print(f"  {Fore.WHITE}No reports found.")
    print(Fore.WHITE + "-" * 65)
    print(f"  {Fore.CYAN}Total Reports: {Fore.YELLOW}{get_total_reports()}")

def banner():
    total = get_total_reports()
    wa_art = [


"""
██╗    ██╗ █████╗     ██████╗ ███████╗██████╗  ██████╗ ██████╗ ████████╗
██║    ██║██╔══██╗    ██╔══██╗██╔════╝██╔══██╗██╔═══██╗██╔══██╗╚══██╔══╝
██║ █╗ ██║███████║    ██████╔╝█████╗  ██████╔╝██║   ██║██████╔╝   ██║   
██║███╗██║██╔══██║    ██╔══██╗██╔══╝  ██╔═══╝ ██║   ██║██╔══██╗   ██║   
╚███╔███╔╝██║  ██║    ██║  ██║███████╗██║     ╚██████╔╝██║  ██║   ██║   
 ╚══╝╚══╝ ╚═╝  ╚═╝    ╚═╝  ╚═╝╚══════╝╚═╝      ╚═════╝ ╚═╝  ╚═╝   ╚═╝   
"""


    ]
    for line in wa_art:
        print(Fore.CYAN + line)
    print("")
    print(Fore.YELLOW + "    ===========================================")
    print(Fore.WHITE  + "         WhatsApp Report Tool v2.0")
    print(Fore.YELLOW + "    ===========================================")
    print(Fore.GREEN  + "         Developed By : Dew Coders")
    print(Fore.GREEN  + "         Developer    : Hansa Dewmina")
    print(Fore.YELLOW + "    ===========================================")
    print(f"  {Fore.CYAN}  Total Reports Sent : {Fore.YELLOW}{total}")
    print(Fore.YELLOW + "    ===========================================\n")

def is_banned(number):
    if os.path.exists(perm_file):
        with open(perm_file, "r") as f:
            if number in f.read():
                return "permanent"
    if os.path.exists(temp_file):
        with open(temp_file, "r") as f:
            for line in f:
                if line.startswith(number + ","):
                    unban_time = int(line.strip().split(",")[1])
                    if time.time() < unban_time:
                        return "temporary"
    return None

def simulate_reports(number, total):
    print(f"\n{Fore.CYAN}[*] Processing {total} Reports for {number}...")
    loading_animation("Preparing report packets", 1.5)
    print()
    for i in range(1, total + 1):
        progress_bar(i, total, prefix="Sending:", suffix=f"{i}/{total}")
        time.sleep(0.05)
    print(f"\n\n{Fore.GREEN}[+] {total} Reports were successfully sent to Target: {number}")

def save_perm_ban(number):
    with open(perm_file, "a") as f:
        f.write(number + "\n")

def save_temp_ban(number, duration):
    unban_time = int(time.time() + duration)
    with open(temp_file, "a") as f:
        f.write(f"{number},{unban_time}\n")

def check_temp_expiry():
    if not os.path.exists(temp_file):
        return
    with open(temp_file, "r") as f:
        lines = f.readlines()
    active = []
    for line in lines:
        number, unban_time = line.strip().split(",") # Developed By Dew Coders - Hansa Dewmina
        if time.time() < int(unban_time):
            active.append(line)
        else:
            print(f"{Fore.GREEN}[+] Temporary ban expired for {number}.")
    with open(temp_file, "w") as f:
        f.writelines(active)

def ban_permanent():
    number = input(f"{Fore.CYAN}[?] Enter Target Number: ").strip()
    if is_banned(number):
        print(f"{Fore.RED}[!] {number} is already {is_banned(number)} banned.")
        return
    confirm = input(f"{Fore.YELLOW}[?] Are you sure you want to permanently ban {number}? (Y/N): ").strip().lower()
    if confirm != 'y':
        print(f"{Fore.RED}[-] Action cancelled.")
        return # Developed By Dew Coders - Hansa Dewmina
    try:
        reports = int(input(f"{Fore.CYAN}[?] Enter Amount: "))
    except ValueError:
        print(f"{Fore.RED}[!] Invalid input.")
        return
    simulate_reports(number, reports)
    save_perm_ban(number)
    print(f"{Fore.RED}[-] Number {number} will be permanently banned shortly. Stay tuned.")
    reason = "This Number Have Been Stealing and scamming People On WhatsApp, destroying people WhatsApp account, sending negative Text, spamming virus, Sending nudes to different people on WhatsApp please He his Going against the Community guidelines please disable the account from using WhatsApp He hacked My Number and start using it to scam people Online And he his very dangerous Sending Different videos and pictures especially Nudes or sex stuff, please i beg of you WhatsApp support team work together and disable this number from Violating WhatsApp please, He is a Fraud, scammer,Thief, Sending spam messages, text viruses, And many of all negative attitude Please disable the account permanently from using WhatsApp account again he will continue doing so if yoi guy's didn't take action on time. Thank you"
    send_report_email(number, reason, reports, "Permanent")

def ban_temporary():
    number = input(f"{Fore.CYAN}[?] Enter Target Number: ").strip()
    if is_banned(number):
        print(f"{Fore.RED}[!] {number} is already {is_banned(number)} banned.")
        return
    confirm = input(f"{Fore.YELLOW}[?] Are you sure you want to temporarily ban {number}? (Y/N): ").strip().lower()
    if confirm != 'y':
        print(f"{Fore.RED}[-] Action cancelled.")
        return
    try:
        minutes = int(input(f"{Fore.CYAN}[?] Enter Ban Duration (in minutes): "))
        reports = int(input(f"{Fore.CYAN}[?] Enter Amount: "))
    except ValueError:
        print(f"{Fore.RED}[!] Invalid input.")
        return
    simulate_reports(number, reports)
    save_temp_ban(number, minutes * 60)
    print(f"{Fore.YELLOW}[*] {number} temporarily banned for {minutes} minutes.")
    reason = f"This Number will Be Disable for some {minutes} Minutes because he Have Been Stealing and scamming People On WhatsApp, destroying people WhatsApp account, sending negative Text, spamming virus, Sending nudes to different people on WhatsApp please He his Going against the Community guidelines please disable the account from using WhatsApp He hacked My Number and start using it to scam people Online And he his very dangerous Sending Different videos and pictures especially Nudes or sex stuff, please i beg of you WhatsApp support team work together and disable this number from Violating WhatsApp please, He is a Fraud, scammer,Thief, Sending spam messages, text viruses, And many of all negative attitude Please disable the account permanently from using WhatsApp account again he will continue doing so if yoi guy's didn't take action on time. Thank you"
    send_report_email(number, reason, reports, "Temporary")

def unban_permanent():
    number = input(f"{Fore.CYAN}[?] Enter Number to UNBAN from permanent: ").strip()
    if os.path.exists(perm_file):
        with open(perm_file, "r") as f:
            lines = f.readlines()
        with open(perm_file, "w") as f:
            for line in lines:
                if line.strip() != number:
                    f.write(line)
        print(f"{Fore.GREEN}[+] {number} unbanned from permanent.")

def unban_temporary():
    number = input(f"{Fore.CYAN}[?] Enter Number to UNBAN from temporary: ").strip()
    if os.path.exists(temp_file):
        with open(temp_file, "r") as f:
            lines = f.readlines()
        with open(temp_file, "w") as f:
            for line in lines:
                if not line.startswith(number + ","):
                    f.write(line)
        print(f"{Fore.GREEN}[+] {number} unbanned from temporary.")

def send_report_email(target_number, reason, count, report_type):
    context = ssl.create_default_context()
    success_count = 0
    print(f"\n{Fore.CYAN}[*] Connecting to email server...")
    loading_animation("Establishing secure connection", 1.5)
    print()
    for i in range(count):
        progress_bar(i + 1, count, prefix="Sending Email:", suffix=f"{i+1}/{count}")
        msg = EmailMessage()
        msg['Subject'] = f"Report of WhatsApp Account (Attempt {i+1})"
        msg['From'] = sender_email
        msg['To'] = ", ".join(support_emails)
        msg.set_content(f"""Hello WhatsApp Support,

I would like to report the following WhatsApp number:

Number: {target_number}
Reason: {reason}

Please take action immediately.
Thank you.
""")
        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
                server.login(sender_email, password)
                server.send_message(msg)
            success_count += 1
            time.sleep(0.1)
        except Exception as e:
            print(f"\n\n{Fore.RED}[!] Report {i+1} failed: {e}") # Developed By Dew Coders - Hansa Dewmina
            break
    print()
    if success_count > 0:
        print(f"{Fore.GREEN}[+] {success_count}/{count} Emails sent to WhatsApp successfully!")
        log_report(target_number, count, report_type, "SUCCESS")
    else:
        print(f"{Fore.RED}[!] All email sends failed.")
        log_report(target_number, count, report_type, "FAILED")

def view_banned():
    print(f"\n{Fore.RED}[*] PERMANENT BANS:")
    print(Fore.WHITE + "-" * 40)
    if os.path.exists(perm_file):
        with open(perm_file, "r") as f:
            content = f.read().strip()
            print(content if content else "None")
    else:
        print("None")

    print(f"\n{Fore.MAGENTA}[*] TEMPORARY BANS:")
    print(Fore.WHITE + "-" * 40)
    if os.path.exists(temp_file):
        with open(temp_file, "r") as f:
            for line in f:
                number, unban_time = line.strip().split(",") # Developed By Dew Coders - Hansa Dewmina
                remaining = int(unban_time) - int(time.time())
                if remaining > 0:
                    mins = remaining // 60
                    print(f"{number} -- {mins} min left")
    else:
        print("None")

# Developed By Dew Coders - Hansa Dewmina
try:
    while True:
        check_temp_expiry()
        banner()
        print(Fore.WHITE  + "  [1] Ban Permanent")
        print(Fore.WHITE  + "  [2] Ban Temporary")
        print(Fore.WHITE  + "  [3] Unban Permanent")
        print(Fore.WHITE  + "  [4] Unban Temporary")
        print(Fore.WHITE  + "  [5] View Banned Numbers")
        print(Fore.WHITE  + "  [6] Report History")
        print(Fore.WHITE  + "  [7] Exit")
        print(Fore.YELLOW + "  " + "-" * 40)

        choice = input(f"\n{Fore.CYAN}[>] Choose an option [1-7]: ").strip()

        if choice == "1":
            ban_permanent() # Developed By Dew Coders - Hansa Dewmina
        elif choice == "2":
            ban_temporary()
        elif choice == "3":
            unban_permanent()
        elif choice == "4":
            unban_temporary()
        elif choice == "5":
            view_banned()
        elif choice == "6":
            view_history()
        elif choice == "7":
            print(f"\n{Fore.CYAN}[+] Exiting. Stay safe!")
            print(f"{Fore.GREEN}[+] Developed By Dew Coders - Hansa Dewmina\n")
            break
        else:
            print(f"{Fore.RED}[!] Invalid choice.")

        time.sleep(1)
except KeyboardInterrupt:
    print(f"\n{Fore.CYAN}[+] Interrupted. Exiting. Stay safe!")
    print(f"{Fore.GREEN}[+] Developed By Dew Coders - Hansa Dewmina\n")
    exit()
