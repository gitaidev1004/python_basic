data = input("이름과 나이를 입력하세요 (예: 홍길동 25): ").split()
name = data[0]
age = int(data[1])
print(f"이름: {name}, 나이: {age}")