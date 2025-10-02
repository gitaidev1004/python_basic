# (1) 모듈화의 장점 (내장함수 기본 소개)
print("=== (1) print & input ===")
print("Hello, Python!")  
print(10, 20, 30, sep="-")
name = "대철"
print(f"안녕하세요, {name}님!")

# (2) 자료형 변환 관련 함수
print("\n=== (2) 자료형 변환 ===")
print(int("10") + 5)
print(float("3.14") + 1)
print(str(100) + "원")
print(bool(0), bool(1))

# (3) 수학 관련 내장 함수
print("\n=== (3) 수학 관련 ===")
print(abs(-10))
print(pow(2, 3))
print(round(3.14159, 2))
print(round(7.5))

# (4) 리스트와 튜플 관련 내장 함수
print("\n=== (4) 리스트/튜플 관련 ===")
print(len("Hello"))
print(max(3, 7, 2, 5))
print(min(3, 7, 2, 5))
print(sum([1, 2, 3, 4, 5]))
print(sorted([3, 1, 4, 1, 5]))
print(sorted([3, 1, 4, 1, 5], reverse=True))

# (5) 타입 확인 및 변환
print("\n=== (5) 타입 확인 ===")
print(type(10), type(3.14), type("hello"))
print(isinstance(10, int))
print(isinstance(3.14, int))

# (6) 문자열 관련 내장 함수
print("\n=== (6) 문자열/zip ===")
print(ord("A"), chr(65))
names = ["기태", "초연", "창훈"]
ages = [20, 21, 19]
print(list(zip(names, ages)))

# (7) 함수형 프로그래밍
print("\n=== (7) map/filter/lambda ===")
def square(n): return n * n
print(list(map(square, [1, 2, 3, 4])))

def is_even(n): return n % 2 == 0
print(list(filter(is_even, [1, 2, 3, 4, 5, 6])))

add = lambda x, y: x + y
print(add(3, 5))
print(list(map(lambda x: x * x, [1, 2, 3, 4])))

# (8) 파일 처리 관련 내장 함수
print("\n=== (8) 파일 처리 ===")
with open("example.txt", "w") as f:
    f.write("Hello, Python!")
with open("example.txt", "r") as f:
    print(f.read())

# (9) 예외 처리 관련 내장 함수
print("\n=== (9) eval & exec ===")
x = 10
print(eval("x + 5"))
code = """
for i in range(3):
    print("반복", i)
"""
exec(code)