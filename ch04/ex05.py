# (1) 최대값과 최소값 찾기
numbers = [3, 7, 2, 9, 4]
print("최댓값:", max(numbers))
print("최솟값:", min(numbers))

max_value = numbers[0]
min_value = numbers[0]
for num in numbers:
    if num > max_value:
        max_value = num
    if num < min_value:
        min_value = num
print("최댓값:", max_value)
print("최솟값:", min_value)

# (2) 숫자의 합 구하기
numbers = [1, 2, 3, 4, 5]
print("합:", sum(numbers))

total = 0
for num in numbers:
    total += num
print("합:", total)

# (3) 특정 값 개수 세기
numbers = [1, 3, 5, 3, 7, 3, 9]
print("3의 개수:", numbers.count(3))

target = 3
count = 0
for num in numbers:
    if num == target:
        count += 1
print(f"{target}의 개수:", count)

# (4) 중복 제거하기
numbers = [1, 3, 3, 5, 7, 7, 9]
print(list(set(numbers)))

unique_numbers = []
for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)
print(unique_numbers)

# (5) 숫자 뒤집기
num = 12345
print(int(str(num)[::-1]))

num = 12345
reverse_num = 0
while num > 0:
    reverse_num = reverse_num * 10 + num % 10
    num //= 10
print(reverse_num)

# (6) 팰린드롬 확인
word = "racecar"
print(word == word[::-1])

word = "racecar"
is_palindrome = True
for i in range(len(word) // 2):
    if word[i] != word[-(i + 1)]:
        is_palindrome = False
        break
print(is_palindrome)