# Nested comprehension
hosts = ["192.168.1.10", "192.168.1.20"]
ports = [22, 80, 443]

targets = []

for host in hosts:
    for port in ports:
        targets.append((host, port))

# Using list comprehension
# targets = [
#     (host, port)
#     for host in hosts
#     for port in ports
# ]

groups = [
    ["explorer.exe", "cmd.exe"],
    ["sample.dll"],
    ["report.pdf", "config.json"]
]
# 중첩 리스트 평탄화 Flattening
files = [
    f
    for group in groups
    for f in group
]

# print(files)
# ['explorer.exe', 'cmd.exe', 'sample.dll', 'report.pdf', 'config.json']

