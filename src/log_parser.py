import re

FAILED_LOGIN_PATTERN = re.compile(
    r"Failed password.*from (?P<ip>\d+\.\d+\.\d+\.\d+)"
)

def parse_failed_logins(log_file):
    failed_attempts = []

    with open(log_file, "r") as file:
        for line in file:
            match = FAILED_LOGIN_PATTERN.search(line)
            if match:
                failed_attempts.append(match.group("ip"))

    return failed_attempts
