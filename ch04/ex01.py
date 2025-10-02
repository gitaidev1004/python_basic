print("=== (1) 할당 연산자 ===")
a = 10
print("a =", a)
a += 5
print("a += 5 →", a)  # 15
a -= 3
print("a -= 3 →", a)  # 12
a *= 2
print("a *= 2 →", a)  # 24
a /= 4
print("a /= 4 →", a)  # 6.0
a //= 2
print("a //= 2 →", a)  # 3
a **= 3
print("a **= 3 →", a)  # 27
a %= 4
print("a %= 4 →", a)  # 3

print("\n=== (2) 비트 연산자 ===")
a = 5  # 0b0101
b = 3  # 0b0011
print("a & b =", a & b)   # 1
print("a | b =", a | b)   # 7
print("a ^ b =", a ^ b)   # 6
print("~a =", ~a)         # -6
print("a << 1 =", a << 1) # 10
print("a >> 1 =", a >> 1) # 2

print("\n=== (3) 삼항 연산자 ===")
x = 10
y = 20
max_value = x if x > y else y
print("최대값 =", max_value)  # 20

print("\n=== (4) 멤버십 연산자 ===")
numbers = [1, 2, 3, 4, 5]
print("3 in numbers:", 3 in numbers)          # True
print("10 in numbers:", 10 in numbers)        # False
print("'a' in 'apple':", "a" in "apple")      # True
print("7 not in numbers:", 7 not in numbers)  # True

print("\n=== (5) 식별 연산자 ===")
a = [1, 2, 3]
b = a
c = [1, 2, 3]
print("a is b:", a is b)           # True
print("a is c:", a is c)           # False
print("a == c:", a == c)           # True
print("a is not c:", a is not c)   # True