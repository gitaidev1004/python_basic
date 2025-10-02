import json

# ① JSON 데이터 저장하기
data = {
    "name": "김기태",
    "age": 25,
    "city": "서울",
    "is_student": False
}
with open("data2.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)
print("data2.json 파일 저장 완료")

# ② JSON 파일 읽기
with open("data2.json", "r", encoding="utf-8") as f:
    loaded_data = json.load(f)
print("읽어온 데이터:", loaded_data)

# ③ 파이썬 객체를 JSON 문자열로 변환
json_str = json.dumps({"name": "이초연", "age": 45, "job": "장군"}, ensure_ascii=False, indent=4)
print("JSON 문자열:\n", json_str)

# ④ JSON 문자열을 파이썬 객체로 변환
json_text = '{"name": "송미선", "age": 30, "city": "경주"}'
parsed_data = json.loads(json_text)
print("문자열 변환 데이터:", parsed_data)

# ⑤ 리스트+딕셔너리 데이터 저장 및 불러오기
people = [
    {"name": "김기태", "age": 25, "city": "서울"},
    {"name": "이초연", "age": 45, "city": "경주"},
    {"name": "송미선", "age": 30, "city": "경주"}
]
with open("people.json", "w", encoding="utf-8") as f:
    json.dump(people, f, ensure_ascii=False, indent=4)

with open("people.json", "r", encoding="utf-8") as f:
    loaded_people = json.load(f)
print("불러온 사람들:", loaded_people)

# ⑥ 예외 처리 예제
try:
    with open("invalid.json", "r", encoding="utf-8") as f:
        data = json.load(f)
except json.JSONDecodeError:
    print("잘못된 JSON 형식입니다.")
except FileNotFoundError:
    print("파일이 존재하지 않습니다.")