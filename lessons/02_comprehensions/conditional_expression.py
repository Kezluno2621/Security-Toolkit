# 조건부 표현식
# C++
# string level = score >= 70 ? "HIGH" : "LOW";

level = "HIGH" if score >= 70 else "LOW"
# 조건이 중간에 위치

# Comprehension 결합
scores = [20, 85, 45, 90, 60]

levels = [
    "HIGH" if score >= 70 else "LOW"
    for score in scores
    # if x >= 40 (40미만 데이터 제외 후 남은 요소 표현식 사용)
]

print(levels)

#----------------------------------------------
# A: 조건부 "필터링"
result = [x for x in scores if x >= 70]

# B: 조건부 "표현식"
result = ["HIGH" if x >= 70 else "LOW" for x in scores]
# 동시에도 사용 가능 14행

