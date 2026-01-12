from log_parser import parse_failed_logins
from detector import detect_bruteforce

LOG_FILE = "../logs/sample_auth.log"
OUTPUT_FILE = "../output/alerts.txt"

def main():
    print("[*] LogGuard Lite started...")

    failed_ips = parse_failed_logins(LOG_FILE)
    suspicious_ips = detect_bruteforce(failed_ips)

    if not suspicious_ips:
        print("[✓] No suspicious activity detected.")
        return

    with open(OUTPUT_FILE, "w") as alert_file:
        for ip, count in suspicious_ips.items():
            alert = f"[ALERT] Brute-force suspected | IP: {ip} | Attempts: {count}\n"
            print(alert.strip())
            alert_file.write(alert)

    print(f"\n[✓] Alerts saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
