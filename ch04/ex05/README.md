## 4.5 주요 알고리즘

### (1) 최대값과 최소값 찾기

```python
numbers = [3, 7, 2, 9, 4]
print("최댓값:", max(numbers))
print("최솟값:", min(numbers))
```

```mermaid
flowchart TD
    A([시작]) --> B["numbers = [3, 7, 2, 9, 4] 리스트 생성"]
    B --> C["최댓값 계산: max(numbers)"]
    C --> D[/"최댓값:, max(numbers)"/]
    D --> E["최솟값 계산: min(numbers)"]
    E --> F[/"최솟값:, min(numbers)"/]
    F --> G([종료])
```

<br>

```python
numbers = [3, 7, 2, 9, 4]
max_value = numbers[0]  # 첫 번째 값을 기준으로 설정
min_value = numbers[0]
for num in numbers:
    if num > max_value:
        max_value = num
    if num < min_value:
        min_value = num
print("최댓값:", max_value)
print("최솟값:", min_value)
```

```mermaid
flowchart TD
    A([시작]) --> B["numbers = [3, 7, 2, 9, 4] 리스트 생성"]
    B --> C["max_value = numbers[0], min_value = numbers[0] 초기화"]
    C --> D["for num in numbers 반복 시작"]
    D --> E{"num > max_value?"}
    E -- 예 --> F["max_value = num"]
    E -- 아니오 --> G["다음 조건 확인"]
    F --> G
    G{"num < min_value?"}
    G -- 예 --> H["min_value = num"]
    G -- 아니오 --> I["다음 반복으로 이동"]
    H --> I
    I --> D
    D --> J[/"최댓값:, max_value"/]
    J --> K[/"최솟값:, min_value"/]
    K --> L([종료])
```

<br><br><br>

### (2) 숫자의 합 구하기

```python
numbers = [1, 2, 3, 4, 5]
print("합:", sum(numbers))
```

```mermaid
flowchart TD
    A([시작]) --> B["numbers = [1, 2, 3, 4, 5] 리스트 생성"]
    B --> C["sum(numbers) 계산하여 합 구함"]
    C --> D[/"'합:', sum(numbers)"/]
    D --> E([종료])
```

<br>


```python
numbers = [1, 2, 3, 4, 5]
total = 0
for num in numbers:
    total += num  # total에 num을 더함
print("합:", total)
```


```mermaid
flowchart TD
    A([시작]) --> B["numbers = [1, 2, 3, 4, 5] 리스트 생성"]
    B --> C["total = 0 초기화"]
    C --> D{"num in numbers 반복"}
    D -->|반복| E["total += num 합계 누적"]
    E --> D
    D -->|반복 종료| F[/"'합:', total"/]
    F --> G([종료])
```

<br><br><br>

### (3) 특정 값 개수 세기

```python
numbers = [1, 3, 5, 3, 7, 3, 9]
print("3의 개수:", numbers.count(3))
```

```mermaid
flowchart TD
    A([시작]) --> B["numbers = [1, 3, 5, 3, 7, 3, 9] 리스트 생성"]
    B --> C[/"'3의 개수:', numbers.count(3))"/]
    C --> D([종료])
```

<br><br><br>

```python
numbers = [1, 3, 5, 3, 7, 3, 9]
target = 3
count = 0
for num in numbers:
    if num == target:
        count += 1
print(f"{target}의 개수:", count)
```

```mermaid
flowchart TD
    A([시작]) --> B["numbers = [1, 3, 5, 3, 7, 3, 9]<br/>리스트 생성<br/>target = 3, count = 0 초기화<br/>for num in numbers 반복 시작"]
    B --> E{"num == target?"}
    E -- 예 --> F["count += 1"]
    E -- 아니오 --> G["다음 반복으로 이동"]
    F --> G
    G --> H{"리스트 끝?"}
    H -- 아니오 --> B
    H -- 예 --> I[/"f'{target}의 개수:', count"/]
    I --> J([종료])
```

<br><br><br>

### (4) 중복 제거하기

```python
numbers = [1, 3, 3, 5, 7, 7, 9]
unique_numbers = list(set(numbers))
print(unique_numbers)
```

```mermaid
flowchart TD
    A([시작]) --> B["numbers = [1, 3, 3, 5, 7, 7, 9] 리스트 생성"]
    B --> C["unique_numbers = list(set(numbers)) 중복 제거"]
    C --> D[/unique_numbers/]
    D --> E([종료])
```

<br>

```python
numbers = [1, 3, 3, 5, 7, 7, 9]
unique_numbers = []
for num in numbers:
    if num not in unique_numbers:  # 리스트에 없는 값만 추가
        unique_numbers.append(num)
print(unique_numbers)
```

```mermaid
flowchart TD
    A([시작]) --> B["numbers = [1, 3, 3, 5, 7, 7, 9] 리스트 생성]<br/>unique_numbers = [] 초기화<br/>for num in numbers 반복 시작"]
    B --> E{"num not in unique_numbers?"}
    E -- 예 --> F["unique_numbers.append(num) 추가"]
    E -- 아니오 --> G["다음 num으로 이동"]
    F --> G
    G --> H[/unique_numbers/]
    H --> I([종료])
```

<br><br><br>

### (5) 숫자 뒤집기

```python
num = 12345
print(int(str(num)[::-1]))
```

```mermaid
flowchart TD
    A([시작]) --> B["num = 12345 초기화"]
    B --> C["str(num)로 문자열 변환"]
    C --> D["슬라이싱 [::-1]으로 문자열 뒤집기"]
    D --> E["int()로 정수 변환"]
    E --> F[/54321/]
    F --> G([종료])
```

<br>

```python
num = 12345
reverse_num = 0
while num > 0:
    reverse_num = reverse_num * 10 + num % 10  # 1의 자리수를 가져와 추가
    num //= 10  # 한 자리 줄이기
print(reverse_num)
```

```mermaid
flowchart TD
    A([시작]) --> B["num = 12345, reverse_num = 0 초기화"]
    B --> C{"num > 0?"}
    C -- 예 --> D["reverse_num = reverse_num * 10 + num % 10"]
    D --> E["num = num // 10"]
    E --> C
    C -- 아니오 --> F[/reverse_num 출력/]
    F --> G([종료])
```

<br><br><br>

### (6) 팰린드롬(Palindrome) 확인

```python
word = "racecar"
print(word == word[::-1])  # 뒤집어서 비교
```

```mermaid
flowchart TD
    A([시작]) --> B["word = 'racecar' 초기화"]
    B --> C["뒤집은 문자열과 원래 문자열 비교: word == word[::-1]"]
    C --> D[/"비교 결과(True/False) 출력"/]
    D --> E([종료])
```

<br>

```python
word = "racecar"
is_palindrome = True
for i in range(len(word) // 2):  # 절반만 비교
    if word[i] != word[-(i + 1)]:    
        is_palindrome = False
        break
print(is_palindrome)
```

```mermaid
flowchart TD
    A([시작]) --> B["word = 'racecar' 초기화, is_palindrome = True"]
    B --> C["for i in range(len(word) // 2)"]
    C --> D{"word[i] != word[-(i+1)]?"}
    D -- 예 --> E["is_palindrome = False 설정, 반복문 종료(break)"]
    D -- 아니오 --> F["다음 i로 반복 계속"]
    E --> G["for 문 종료"]
    F --> C
    G --> H[/"is_palindrome 출력"/]
    H --> I([종료])
```

<br><br><br>