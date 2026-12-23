# 집합(중복 허용하지 않고, 순서 보장 하지 않음)
ips = [
    "192.168.0.10",
    "192.168.0.20",
    "192.168.0.10",
    "192.168.0.30"
]

unique_ips = set(ips)

print(unique_ips)
print(len(unique_ips))

# 메서드	                    기능
# add(x)	                요소 추가
# remove(x)	                요소 삭제, 없으면 오류
# discard(x)	            요소 삭제, 없어도 오류 없음
# union()	                합집합
# intersection()	        교집합
# difference()	            차집합
# symmetric_difference()	대칭 차집합

#---------------------

collected_ips = {
    "192.0.2.10",
    "192.0.2.20",
    "192.0.2.30"
}

malicious_ips = {
    "192.0.2.30",
    "192.0.2.40"
}

detected = collected_ips & malicious_ips

print(detected)

#---------------------

