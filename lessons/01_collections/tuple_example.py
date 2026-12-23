# 생성 이후 요소 변경 불가
connection = ("192.168.0.10", 443, "TCP")

print(connection)
print(connection[0])
print(connection[1])

#언패킹 = C++(구조적 바인딩)
ip, port, protocol = connection

print(f"IP: {ip}")
print(f"Port: {port}")
print(f"Protocol: {protocol}")

#---------------------
connection = ("192.168.0.10", 443, "TCP")

ip = connection[0]
port = connection[1]
protocol = connection[2]

# auto connection = make_tuple("192.168.0.10", 443, "TCP");

# auto [ip, port, protocol] = connection;
