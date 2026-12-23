files = [
    "explorer.exe",
    "cmd.exe",
    "report.pdf",
    "config.json",
    "sample.exe",
    "network.log",
    "system.log",
    "document.pdf",
    "config.json"
]

#-- Your code here
print("=== File Classification Report ===")

print("Total files:", len(files))
print("Unique files:", len(set(files)))

classification = {}

for f in files:
    # 마지막 마침표부터 확장자 추출
    if "." in f:
        extension = f[f.rfind("."):]
        # Key가 없으면 빈 리스트를 생성하고
        # 해당 리스트에 파일명 추가
        classification.setdefault(extension, []).append(f)

# 확장자를 Key로, 해당 파일 목록의 길이를 Value로 하는
# 새로운 Dictionary 생성
statistics = {
    ext: len(classification[ext])
    for ext in classification
}

print("\nFile Classification Statistics:")

# Dictionary의 Key와 Value를 Tuple Unpacking으로 가져오기
for ext, count in statistics.items():
    # f-string을 이용해 확장자와 파일 개수 출력
    print(f"{ext}: {count}")



print("\n File Classification")

for ext, files in classification.items():
    print(f"{ext}: {files}")

print("\nExecutable Files")

for f in classification.get(".exe", []):
    print(f)

print("\n[Unique Extensions]")

print(sorted(classification))
