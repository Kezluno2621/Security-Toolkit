files = ["explorer.exe", "cmd.exe", "report.pdf"]
             # 0(-3)       1(-2)       2(-1)
print(files)
print(type(files))
print(len(files))


file_info = ["explorer.exe", 1024, True] # 다른 타입도 저장 가능

#---------------------

print(files[0])
print(files[1])
print(files[-1])
print(files[-2])

#---------------------

files.append("sample.exe")
print(files)

files.remove("report.pdf")
print(files)

removed = files.pop()
print("Removed:", removed)

files.sort()
print(files)

#---------------------
# for file in files:
#     print(file)   # 리스트 순회

# for index, file in enumerate(files): # 인덱스 까지 포함
#     print(index, file)

# 메서드	        기능	                C++ 비교
# append(x)	        마지막에 요소 추가	    push_back()
# extend(iterable)	여러 요소 추가	        insert() 범위 삽입
# insert(i, x)	    특정 위치에 삽입	    insert()
# remove(x)	        첫 번째 일치 요소 삭제	탐색 후 erase()
# pop(i)	        요소 삭제 및 반환	    erase()와 유사
# clear()	        전체 삭제	            clear()
# sort()	        리스트 자체 정렬	    std::sort()
# reverse()	        순서 반전	            std::reverse()
# count(x)	        특정 값의 개수	        std::count()
# index(x)	        첫 번째 일치 위치	    std::find()와 유사
