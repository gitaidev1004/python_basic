# (1) 함수 정의와 호출
def greet(name):
    """사용자 이름을 받아 인사하는 함수"""
    print(f"안녕하세요, {name}님!")

greet("철수")


# (2) 매개변수와 반환값
def add(a, b):
    """두 수를 더한 결과 반환"""
    return a + b

print("add 결과:", add(3, 5))


# (3) 기본값 매개변수
def greet_default(name="친구"):
    print(f"안녕하세요, {name}님!")

greet_default()
greet_default("영희")


# (4) 가변 매개변수
def print_numbers(*args):
    """여러 개 숫자 출력"""
    for num in args:
        print(num, end=" ")
    print()

print_numbers(1, 2, 3, 4, 5)


def print_info(**kwargs):
    """키워드 인자 출력"""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="철수", age=20, city="서울")


# (5) 람다 함수
add_lambda = lambda x, y: x + y
print("람다 add 결과:", add_lambda(3, 5))

numbers = [3, 1, 4, 1, 5, 9]
sorted_numbers = sorted(numbers, key=lambda x: -x)
print("내림차순 정렬:", sorted_numbers)


# (6) 함수의 활용 - 데이터 전처리
# ① 결측치 처리 함수
def fill_missing(data, fill_value=0):
    """
    리스트 데이터에서 None(결측치)을 지정된 값으로 대체
    :param data: 리스트
    :param fill_value: 채울 값(기본값=0)
    :return: 결측치가 처리된 리스트
    """
    return [fill_value if v is None else v for v in data]

# ② 이상치 처리 함수
def remove_outliers(data, lower, upper):
    """
    리스트 데이터에서 이상치 제거
    :param data: 리스트
    :param lower: 허용 최소값
    :param upper: 허용 최대값
    :return: 이상치가 제거된 리스트
    """
    return [v for v in data if lower <= v <= upper]


# 데이터 전처리 예제
raw_data = [10, None, 25, -5, 100, 30, None, 50]

print("원본 데이터:", raw_data)

# 결측치 처리
cleaned_data = fill_missing(raw_data, fill_value=0)
print("결측치 처리 데이터:", cleaned_data)

# 이상치 처리 (0 이상 50 이하만 허용)
final_data = remove_outliers(cleaned_data, 0, 50)
print("이상치 처리 데이터:", final_data)