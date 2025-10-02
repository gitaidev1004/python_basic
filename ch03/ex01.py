# 리스트의 생성
numbers = [1, 2, 3, 4, 5]
words = ["apple", "banana", "cherry"]
mixed = [1, "hello", 3.14, True]
nested = [[1, 2], [3, 4]]
empty_list = list()
char_list = list("hello")
range_list = list(range(5))
print("creation:", numbers, words, mixed, nested, empty_list, char_list, range_list)

# 리스트의 접근
fruits = ["apple", "banana", "cherry", "date", "elderberry"]
print("first:", fruits[0])
print("last:", fruits[-1])
nums = list(range(7))
print("slice 1:4", nums[1:4])
print("slice :3", nums[:3])
print("slice 3:", nums[3:])
print("every 2:", nums[::2])

# 리스트의 수정
lst = [1, 2, 3]
lst.append(4)
lst.insert(1, 100)
lst.extend([5, 6])
print("after add:", lst)
lst.remove(100)
popped = lst.pop()
del lst[1]
print("after del/pop:", lst, "popped:", popped)
lst.clear()
print("cleared:", lst)

# 리스트의 정렬
lst = [4, 1, 3, 5, 2, 2]
lst[1] = 200
print("changed:", lst)
lst.sort()
print("sorted asc:", lst)
lst.sort(reverse=True)
print("sorted desc:", lst)
lst.reverse()
print("reversed:", lst)
print("index of 3:", lst.index(3) if 3 in lst else None)
print("count of 2:", lst.count(2))

# 리스트의 내장함수와 컴프리헨션
lst = [1, 2, 3, 4, 5]
print("len/max/min/sum:", len(lst), max(lst), min(lst), sum(lst))
squares = [x**2 for x in range(5)]
evens = [x for x in range(10) if x % 2 == 0]
combined = [f"{i}:{v}" for i, v in enumerate(["a","b","c"])]
print("comprehensions:", squares, evens, combined)