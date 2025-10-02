from collections import Counter, defaultdict

# 딕셔너리의 생성
person = {"name": "김기태", "age": 25, "city": "Seoul"}
person2 = dict(name="Kim", age=25, city="Seoul")
person3 = dict([("name","Kim"), ("age",25)])
squares = {x: x**2 for x in range(1,6)}
print("creation:", person, person2, person3, squares)

# 딕셔너리의 접근과 수정
person = {"name": "Kim", "age": 25}
print("person['name']:", person["name"])
print("person.get('job'):", person.get("job"))
print("person.get('job','Unknown'):", person.get("job","Unknown"))
person["age"] = 30
person["job"] = "Engineer"
print("modified/added:", person)

# 딕셔너리의 메서드 활용
person = {"name": "Kim", "age": 35, "city": "Seoul", "job":"dev"}
print("keys:", list(person.keys()))
print("values:", list(person.values()))
print("items:", list(person.items()))
person.update({"age": 36, "country":"Korea"})
popped_age = person.pop("age")
print("after update & pop:", person, "popped_age:", popped_age)
del person["job"]
print("after del job:", person)
person.clear()
print("cleared:", person)

# 딕셔너리의 반복문
person = {"a":1, "b":2, "c":3}
for key in person:
    print("key/value:", key, person[key])
for key, value in person.items():
    print("item:", key, value)

# 딕셔너리의 활용
keys = ["name","age","city"]
values = ["Kim", 25, "Seoul"]
person = dict(zip(keys, values))
print("zip->dict:", person)
words = ["apple","banana","apple","orange","banana","apple"]
word_count = Counter(words)
print("Counter:", word_count)
dd = defaultdict(int)
dd["apple"] += 1
print("defaultdict:", dd)