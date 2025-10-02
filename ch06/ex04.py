import pickle
import json

# (1) 저장할 데이터 준비
user1 = {"name": "김기태", "age": 25, "city": "서울"}
user2 = {"name": "이초연", "age": 45, "job": "장군"}
numbers = [1, 2, 3, 4, 5]

# (2) 피클 파일 저장 (여러 객체 직렬화)
with open("data.pkl", "wb") as f:
    pickle.dump(user1, f)
    pickle.dump(user2, f)
    pickle.dump(numbers, f)
print("피클 파일에 데이터 저장 완료")

# (3) 피클 파일 읽기 (역직렬화)
with open("data.pkl", "rb") as f:
    loaded_user1 = pickle.load(f)
    loaded_user2 = pickle.load(f)
    loaded_numbers = pickle.load(f)

print("복원된 데이터:", loaded_user1, loaded_user2, loaded_numbers)

# (4) 예외 처리 예제
try:
    with open("not_exist.pkl", "rb") as f:
        pickle.load(f)
except FileNotFoundError:
    print("파일이 존재하지 않습니다.")
except pickle.UnpicklingError:
    print("피클 파일을 불러오는 중 오류 발생")

# (5) JSON 방식 직렬화 (대체 방법)
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(user1, f, ensure_ascii=False)

with open("data.json", "r", encoding="utf-8") as f:
    json_data = json.load(f)

print("JSON 복원 데이터:", json_data)