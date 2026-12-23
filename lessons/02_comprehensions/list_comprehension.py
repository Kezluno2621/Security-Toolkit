# [표현식 for 변수 in 반복대상 if 조건]

# 1. filtering
files = [
    "explorer.exe",
    "report.pdf",
    "CMD.EXE",
    "sample.dll",
    "system.log"
]

executables = [
    f for f in files
    if f.lower().endswith(".exe")
]

print(executables)

# 2. mapping - 데이터 변환
normalized = [f.lower() for f in files]

print(normalized)

# 3. filtering + mapping
executables = [
    f.lower()
    for f in files
    if f.lower().endswith(".exe")
]
