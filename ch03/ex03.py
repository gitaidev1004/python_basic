# 셋의 생성
numbers = {1, 2, 3, 4, 5}
words = {"apple", "banana", "cherry"}
mixed = {1, "hello", 3.14, True}
empty_set = set()  # {}는 빈 딕셔너리!
list_to_set = set([1,2,3,3,2,1])
string_to_set = set("hello")
print("creation:", numbers, words, mixed, empty_set, list_to_set, string_to_set)

# 셋의 중복성 제거
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = list(set(numbers))
print("unique from list:", unique_numbers)

# 셋의 집합 연산
A = {1,2,3}
B = {3,4,5}
print("A|B (union):", A | B)
print("A.union(B):", A.union(B))
print("A&B (intersection):", A & B)
print("A.intersection(B):", A.intersection(B))
print("A-B (difference):", A - B)
print("A.difference(B):", A.difference(B))
print("A^B (symmetric_difference):", A ^ B)
print("A.symmetric_difference(B):", A.symmetric_difference(B))

# 셋의 메서드 활용
s = {1,2,3}
s.add(4)
print("after add:", s)
s.remove(2)
s.discard(99)  # no error
print("after remove & discard:", s)
popped = s.pop()
print("popped (random):", popped, "remaining:", s)
s.clear()
print("cleared set:", s)
s = {1,2,3}
print("3 in s?", 3 in s, "10 in s?", 10 in s)

# 셋을 리스트로 변환
s = {10, 20, 30}
lst = list(s)
print("set->list (order not guaranteed):", lst)