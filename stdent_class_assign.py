import random

# 학생 명단 파일 읽기
file_name = "students.txt"

with open(file_name, "r", encoding="utf-8") as f:
    students = [line.strip() for line in f if line.strip()]

# 학생 수 확인
if len(students) != 41:
    print(f"학생 수가 41명이 아닙니다. 현재 학생 수: {len(students)}명")
    exit()

# 학생 명단 랜덤 섞기
random.shuffle(students)

# 반 인원 구성 (9명 1개 반, 8명 4개 반)
class_sizes = [9, 8, 8, 8, 8]

# 반 배정
classes = []
start = 0

for size in class_sizes:
    classes.append(students[start:start + size])
    start += size

# 결과 출력
for i, class_students in enumerate(classes, start=1):
    print(f"\n=== {i}반 ({len(class_students)}명) ===")
    for j, student in enumerate(class_students, start=1):
        print(f"{j}. {student}")