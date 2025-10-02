print("=== (1) if 문 ===")
age = 18
if age >= 18:  # age가 18 이상이면 실행
    print("성인입니다.")

age = 16
if age >= 18:
    print("성인입니다.")  # 실행되지 않음


print("\n=== (2) if-else 문 ===")
age = 16
if age >= 18:
    print("성인입니다.")
else:
    print("미성년자입니다.")


print("\n=== (3) if-elif-else 문 ===")
score = 85
if score >= 90:
    print("A 학점입니다.")
elif score >= 80:
    print("B 학점입니다.")
elif score >= 70:
    print("C 학점입니다.")
else:
    print("F 학점입니다.")


print("\n=== (4) 중첩 if 문 ===")
age = 20
is_student = True
if age >= 18:
    if is_student:
        print("성인이지만 학생입니다.")
    else:
        print("성인입니다.")
else:
    print("미성년자입니다.")


print("\n=== (5) if 문에서 다양한 조건 사용하기 ===")
# ① 논리 연산자 사용
age = 20
is_student = True
if age >= 18 and is_student:
    print("성인이지만 학생입니다.")

# ② 비교 연산자 사용
num = 10
if num == 10:  # num이 10과 같으면
    print("10입니다.")
if num != 5:  # num이 5와 다르면
    print("5가 아닙니다.")
if num > 5:  # num이 5보다 크면
    print("5보다 큽니다.")

# ③ in 연산자 사용
fruit = "apple"
if fruit in ["apple", "banana", "cherry"]:
    print("과일 리스트에 포함됨")


print("\n=== (6) 조건문 한 줄로 표현 (삼항 연산자) ===")
age = 20
status = "성인" if age >= 18 else "미성년자"
print(status)


print("\n=== (7) match-case 문 ===")
grade = "B"
match grade:
    case "A":
        print("최고 점수입니다!")
    case "B":
        print("좋은 점수입니다.")
    case "C":
        print("괜찮은 점수입니다.")
    case _:
        print("다시 노력하세요!")