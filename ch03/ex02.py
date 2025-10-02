# 튜플 생성
numbers = (1, 2, 3, 4, 5)
words = ("apple", "banana", "cherry")
mixed = (1, "hello", 3.14, True)
nested = ((1, 2), (3, 4))
empty_tuple = tuple()
char_tuple = tuple("hello")
range_tuple = tuple(range(5))
Tuple1 = 1, 2, 3  # 쉼표만으로 생성
single2 = (5,)
single3 = 5,
print("creation:", numbers, words, mixed, nested, empty_tuple, char_tuple, range_tuple, 
      Tuple1, single2, single3)

# 튜플의 접근
fruits = ("apple", "banana", "cherry")
print("first:", fruits[0])
print("last:", fruits[-1])
nums = tuple(range(7))
print("slice 1:4", nums[1:4])
print("every 2:", nums[::2])

# 튜플의 불변성
t = (1, 2, 3)
try:
    t[0] = 100  # will raise TypeError
except TypeError as e:
    print("immutability test raised:", type(e).__name__)
# To "change", create a new tuple:
t = (100,) + t[1:]
print("new tuple:", t)

# 튜플의 연산과 함수 활용
a = (1, 2, 3)
b = (4, 5, 6)
c = a + b
print("concat:", c)
print("repeat:", a * 3)
t = (10, 20, 30, 40, 50, 20)
print("len/max/min/count/index:", len(t), max(t), min(t), t.count(20), t.index(30))

# 튜플의 언패킹
a, b, c = (10, 20, 30)
print("unpacked:", a, b, c)
x, y = 1, 2
x, y = y, x
print("swapped:", x, y)