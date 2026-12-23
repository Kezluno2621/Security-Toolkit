# 1. disctionary comprehension
connections = {
    "192.168.1.10": 120,
    "192.168.1.20": 15,
    "192.168.1.30": 350,
    "192.168.1.40": 8
}

suspicious = {
    ip: count
    for ip, count in connections.items()
    if count >= 100
}

# print(suspicious)
# '192.168.1.10': 120, '192.168.1.30': 350}
#----------------------------------------------
# 2. set comprehension
logs = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.10",
    "192.168.1.30",
    "192.168.1.20"
]

unique_ips = {ip for ip in logs}
# print(sorted(unique_ips))
# ['192.168.1.10', '192.168.1.20', '192.168.1.30']

# files = ["sample.EXE", "cmd.exe", "report.PDF"]

# extensions = {
#     f[f.rfind("."):].lower()
#     for f in files
#     if "." in f
# }

# print(sorted(extensions))

