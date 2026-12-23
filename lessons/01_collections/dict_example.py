file_info = {
    "name": "sample.exe",
    "size": 4096,
    "extension": ".exe",
    "is_executable": True
}

print(file_info)
print(file_info["name"])
print(file_info["size"])

#---------------------

file_info["size"] = 8192 # 수정
file_info["sha256"] = "example_hash" # 추가

print(file_info)

#---------------------
# 메서드	    기능
# keys()	모든 키 조회
# values()	모든 값 조회
# items()	키와 값 조회
# get(key)	안전한 값 조회
# update()	여러 데이터 추가 및 수정
# pop(key)	특정 키 삭제 및 값 반환
# clear()	전체 삭제

print(file_info.get("name"))
print(file_info.get("author", "Unknown"))
# 존재하지 않는 키 조회 시 None 반환, 두 번째 인자로 기본값 설정 가능

for key, value in file_info.items():
    print(f"{key}: {value}")
