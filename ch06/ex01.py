class CustomError(Exception):
    """사용자 정의 예외"""
    pass

def divide_numbers(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("X 0으로 나눌 수 없습니다.")
        return None
    except TypeError:
        print("X 숫자가 아닌 값이 입력되었습니다.")
        return None
    else:
        print(f"나누기 성공! 결과: {result}")
        return result
    finally:
        print("divide_numbers 함수 실행이 종료되었습니다.")

def read_file(filename):
    file = None
    try:
        file = open(filename, "r")
        data = file.read()
        print("파일 읽기 성공:", data)
    except FileNotFoundError:
        print("X 파일이 존재하지 않습니다.")
    finally:
        if file:
            file.close()
            print("파일이 닫혔습니다.")

def check_positive(value):
    try:
        if value <= 0:
            raise CustomError("양수가 아닙니다. 양수를 입력하세요.")
        print("올바른 입력:", value)
    except CustomError as e:
        print(f"X 사용자 정의 예외 발생: {e}")

# 실행 예시
divide_numbers(10, 2)
divide_numbers(5, 0)
divide_numbers("10", 2)

read_file("test.txt")

check_positive(10)
check_positive(-3)