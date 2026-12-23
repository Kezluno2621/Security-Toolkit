data = [10, 20, 30, 40, 50, 60]

print(data[1:4])
print(data[::2])
print(data[1::2])
print(data[::-1])
print(data[-3:])

print("\n")
# 보안 분야 활용 - 바이너리 헤더 추출

data = bytes.fromhex("4D 5A 90 00 03 00 00 00")

print(data[:2]) # b'MZ'
print(data[:2].hex()) # 4d5a
print(data[2:6].hex()) # 90000300

