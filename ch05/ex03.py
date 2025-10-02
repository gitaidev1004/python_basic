# (1) 모듈 불러오기 예제
import math
import random
import datetime

# (2) 사용자 정의 모듈
import my_module
from my_module import add, subtract
import my_module as mm

# (3) 패키지 불러오기 예제
import math_package
from math_package.addition import add as add_pkg
from math_package.subtraction import subtract as sub_pkg


def main():
    # my_module 활용
    print("my_module add:", my_module.add(5, 3))
    print("my_module subtract:", my_module.subtract(10, 7))

    # from-import 활용
    print("from-import add:", add(2, 4))
    print("from-import subtract:", subtract(9, 2))

    # alias 활용
    print("alias add:", mm.add(10, 5))

    # 패키지 활용
    print("패키지 add:", math_package.add(10, 5))
    print("패키지 subtract:", math_package.subtract(8, 3))
    print("패키지 모듈 직접 호출 add:", add_pkg(7, 2))
    print("패키지 모듈 직접 호출 subtract:", sub_pkg(7, 2))

    # 표준 모듈 활용
    print("math.sqrt:", math.sqrt(16))
    print("math.factorial:", math.factorial(5))
    print("math.pi:", math.pi)

    print("random.randint:", random.randint(1, 10))
    print("random.choice:", random.choice(["사과", "바나나", "포도"]))

    now = datetime.datetime.now()
    print("현재 시각:", now)


if __name__ == "__main__":
    main()
