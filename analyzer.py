failed_attempts = {}
successful_logins = {}
user_activity = {}

def is_internal_ip(ip):
    return ip.startswith("192.168.") or ip.startswith("127.") or ip.startswith("10.")

with open("sample_logs.txt", "r") as file:
    logs = file.readlines()

for line in logs:
    parts = line.split()

    ip = None
    user = None
    action = None

    for part in parts:
        if part.startswith("ip="):
            ip = part.split("=")[1]
        elif part.startswith("user="):
            user = part.split("=")[1]

    if "LOGIN_FAILED" in line:
        action = "FAILED"
    elif "LOGIN_SUCCESS" in line:
        action = "SUCCESS"

    # Track failed attempts
    if action == "FAILED":
        if ip in failed_attempts:
            failed_attempts[ip] += 1
        else:
            failed_attempts[ip] = 1

    # Track successful logins
    if action == "SUCCESS":
        successful_logins[ip] = successful_logins.get(ip, 0) + 1

    # Track user targeting
    if user:
        user_activity[user] = user_activity.get(user, 0) + 1

#  REPORTING

print("\n=== Failed Login Attempts by IP ===")
for ip, count in failed_attempts.items():
    print(f"{ip}: {count}")

print("\n=== Suspicious Activity ===")

for ip, count in failed_attempts.items():

    # Rule 1: Brute force attempt
    if count >= 3:
        print(f"[ALERT] Possible brute force from {ip} ({count} failed attempts)")

    # Rule 2: External IP attacking
    if not is_internal_ip(ip) and count >= 2:
        print(f"[ALERT] External IP {ip} shows suspicious activity")

    # Rule 3: Success after failures
    if ip in successful_logins and count >= 2:
        print(f"[CRITICAL] {ip} had failed attempts followed by a successful login")

print("\n=== Targeted Users ===")
for user, count in user_activity.items():
    if count >= 3:
        print(f"[WARNING] User '{user}' targeted {count} times")