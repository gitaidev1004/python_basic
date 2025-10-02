# (1) for 문 예제
print("=== for 문 예제 ===")

# ① 기본 구조
for i in [1, 2, 3]:
    print("기본 구조:", i)

# ② 리스트 요소 출력
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print("리스트 요소:", fruit)

# ③ range()를 이용한 반복
for i in range(5):
    print("range 기본:", i)

for i in range(1, 10, 2):
    print("range 증가:", i)

# ④ 문자열 반복
for char in "Python":
    print("문자열 요소:", char)

# ⑤ enumerate()를 활용한 인덱스 포함 반복
colors = ["red", "green", "blue"]
for index, color in enumerate(colors):
    print("enumerate:", index, color)

# ⑥ 중첩 for 문
for i in range(3):
    for j in range(2):
        print(f"중첩 for: i={i}, j={j}")


# (2) while 문 예제
print("\n=== while 문 예제 ===")

# ① 기본 구조
i = 0
while i < 3:
    print("기본 while:", i)
    i += 1

# ② 1부터 5까지 출력
i = 1
while i <= 5:
    print("1부터 5까지:", i)
    i += 1

# (③, ④는 사용자 입력 기반이라 실행 시 대화 필요 → 생략 가능)


# (3) do-while 흉내내기
print("\n=== do-while 흉내내기 ===")
count = 0
while True:
    print("최소 1회 실행:", count)
    count += 1
    if count >= 3:  # 3번까지만 실행
        break


# (4) break, continue, else
print("\n=== break, continue, else 예제 ===")

# ① break
for i in range(10):
    if i == 5:
        break
    print("break 예제:", i)

# ② continue
for i in range(5):
    if i == 2:
        continue
    print("continue 예제:", i)

# ③ else
for i in range(3):
    print("else 예제:", i)
else:
    print("반복문이 정상적으로 종료되었습니다.")