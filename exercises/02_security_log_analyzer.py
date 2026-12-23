logs = [
    {"ip": "192.168.1.10", "user": "admin", "status": "FAIL"},
    {"ip": "192.168.1.20", "user": "guest", "status": "SUCCESS"},
    {"ip": "192.168.1.10", "user": "root", "status": "FAIL"},
    {"ip": "192.168.1.30", "user": "user1", "status": "SUCCESS"},
    {"ip": "192.168.1.10", "user": "admin", "status": "FAIL"},
    {"ip": "192.168.1.40", "user": "root", "status": "FAIL"},
    {"ip": "192.168.1.20", "user": "guest", "status": "SUCCESS"},
    {"ip": "192.168.1.40", "user": "admin", "status": "FAIL"}
]

# Your code here

print("=== Security Log Analysis Report ===")
print(f"Total logs: {len(logs)}")

failed_logins = [
    log for log in logs
    if log["status"] == "FAIL"]
print(f"Failed logins: {len(failed_logins)}")

successful_logins = [
    log for log in logs
    if log["status"] == "SUCCESS"]
print(f"Successful logins: {len(successful_logins)}")

unique_ips = {log["ip"] for log in logs}
print("\n[Unique IP Addresses]")
for ip in sorted(unique_ips):
    print(ip)

print("\nFailed Login Users")
failed_users = {log["user"] for log in failed_logins}
# (failed_logins에서 user를 추출하여 set으로 만들었음)
for user in sorted(failed_users):
    print(user)

# failed_ip_counts = {
#     ip: sum(1 for log in logs
#             if log["ip"] == ip and log["status"] == "FAIL")
#     for ip in suspicious_ips
    # 이렇게 생성할 경우 O(N*K) 시간복잡도를 가지게 됨. (N: logs의 길이, K: suspicious_ips의 길이)
# }

failed_ip_counts = {}
for log in failed_logins: # 활용
    ip = log["ip"]

    failed_ip_counts[ip] = failed_ip_counts.get(ip, 0) + 1
    # 이렇게 하면 O(N) 시간복잡도로 해결 가능

print("\n[Failed Login Statistics]")
for failed_ips, count in failed_ip_counts.items():
    print(f"{failed_ips}: {count}")

print("\n[Suspicious IPs]")
for failed_ips, count in failed_ip_counts.items():
    if count >= 3:
        print(f"{failed_ips}")

risk_levels={
    ip: "HIGH" if count >= 3 else "Low"
    for ip, count in failed_ip_counts.items()}

print("\n[Risk Classification]")
for ip, status in risk_levels.items():
    print(f"{ip}: {status}")

