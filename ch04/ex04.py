# (1) 리스트 내포
print("=== (1) 리스트 내포 ===")

# ① 기본 구조
numbers = [i for i in range(5)]
print("기본 구조:", numbers)

# ② 기존 방식과 리스트 내포 비교
numbers_for = []
for i in range(5):
    numbers_for.append(i)
print("기존 for문:", numbers_for)

numbers_comp = [i for i in range(5)]
print("리스트 내포:", numbers_comp)

# ③ 제곱값 리스트 생성
squares = [i**2 for i in range(1, 6)]
print("제곱값 리스트:", squares)

# ④ 문자열 리스트 변환
words = ["python", "java", "c++"]
upper_words = [word.upper() for word in words]
print("대문자 변환:", upper_words)


# (2) 리스트 내포 + 조건문
print("\n=== (2) 리스트 내포 + 조건문 ===")

# ① 기본 구조
evens = [i for i in range(10) if i % 2 == 0]
print("짝수만:", evens)

# ② 문자열 필터링
fruits = ["apple", "banana", "cherry", "avocado"]
a_fruits = [fruit for fruit in fruits if fruit.startswith("a")]
print("a로 시작:", a_fruits)


# (3) 리스트 내포 + if-else
print("\n=== (3) 리스트 내포 + if-else ===")

numbers = [i if i % 2 == 0 else i**2 for i in range(10)]
print("짝수/홀수 변환:", numbers)


# (4) 리스트 내포 + 중첩 for 문
print("\n=== (4) 리스트 내포 + 중첩 for 문 ===")

# ② 구구단 결과 리스트 생성
multiplication_table = [f"{i}x{j}={i*j}" for i in range(2, 4) for j in range(1, 4)]
print("구구단 결과:", multiplication_table)

# ③ 2차원 리스트 평탄화
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat_list = [num for row in matrix for num in row]
print("평탄화:", flat_list)


# (5) 튜플 내포
print("\n=== (5) 튜플 내포 ===")

# ② 튜플 내포 사용
numbers_tuple = tuple(i for i in range(5))
print("튜플 내포:", numbers_tuple)

# ③ 제너레이터 표현식 사용
numbers_gen = (i for i in range(5))
print("제너레이터 객체:", numbers_gen)
print("제너레이터 → 튜플:", tuple(numbers_gen))