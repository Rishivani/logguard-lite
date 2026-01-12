from collections import Counter

THRESHOLD = 5

def detect_bruteforce(failed_ips):
    ip_counts = Counter(failed_ips)

    suspicious = {
        ip: count
        for ip, count in ip_counts.items()
        if count >= THRESHOLD
    }

    return suspicious
