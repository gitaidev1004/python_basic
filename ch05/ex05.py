# (1) math 모듈 활용
import math
print("파이 값:", math.pi)
print("자연상수 e:", math.e)
print("16의 제곱근:", math.sqrt(16))
print("5!:", math.factorial(5))
print("24와 36의 최대공약수:", math.gcd(24, 36))

# (2) random 모듈 활용
import random
print("0~1 사이 난수:", random.random())
print("1~10 사이 정수 난수:", random.randint(1, 10))
print("랜덤 선택:", random.choice(["apple", "banana", "cherry"]))
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print("섞인 리스트:", numbers)

# (3) datetime 모듈 활용
import datetime
now = datetime.datetime.now()
print("현재 시간:", now)
birthday = datetime.date(2000, 5, 10)
print("생일:", birthday)
print("형식 지정:", now.strftime("%Y-%m-%d %H:%M:%S"))

# (4) time 모듈 활용
import time
print("현재 시간(초):", time.time())
print("3초 대기 후 출력...")
time.sleep(3)
print("출력 완료!")

# (5) os 모듈 활용
import os
print("현재 작업 디렉터리:", os.getcwd())
print("환경 변수 PATH:", os.getenv("PATH"))

# (6) sys 모듈 활용
import sys
print("파이썬 버전:", sys.version)

# (7) re 모듈 활용
import re
text = "My phone number is 010-1234-5678"
pattern = r"\d{3}-\d{4}-\d{4}"
match = re.search(pattern, text)
if match:
    print("찾은 번호:", match.group())
print("번호 마스킹:", re.sub(pattern, "XXX-XXXX-XXXX", text))

# (8) json 모듈 활용
import json
data = {"name": "김기태", "age": 25}
json_string = json.dumps(data)
print("JSON 문자열:", json_string)
parsed_data = json.loads(json_string)
print("파싱된 이름:", parsed_data["name"])

# (9) collections 모듈 활용
from collections import Counter, defaultdict
fruits = ["apple", "banana", "apple", "cherry", "banana", "banana"]
count = Counter(fruits)
print("과일 개수:", count)
d = defaultdict(int)
d["a"] += 1
print("defaultdict a:", d["a"], " b:", d["b"])
