## 4.3 반복문

### (1) for 문

```python
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
```

```mermaid
flowchart TD
    A([시작]) --> B1
    B1["fruits = ['apple','banana','cherry']"] --> C1["fruit 반복 시작"]

    C1 --> D1["fruit = 'apple'"] --> E1[/'apple' 출력/]
    E1 --> F1["다음 fruit"]
    F1 --> D2["fruit = 'banana'"] 
    D2 --> E2[/ 'banana' 출력 /]
    E2 --> F1
    F1 --> D3["fruit = 'cherry'"]
    D3 --> E3[/ 'cherry' 출력 /]
    E3 --> F1
    F1 --> G1([끝]) 
```

<br>

```python
for i in range(5):  # 0부터 4까지 반복
    print(i)
```

```mermaid
flowchart TD
    A([시작]) --> B["i = 0 (range 시작)"]
    B --> C{"i < 5"}
    C -- 예 --> D[/i 출력/]
    D --> E["i = i + 1"]
    E --> C
    C -- 아니오 --> F([끝])
```

<br>

```python
for i in range(1, 10, 2):  # 1부터 9까지 2씩 증가
    print(i)
```

```mermaid
flowchart TD
    A([시작]) --> B["i = 1 (range 시작)"]
    B --> C{"i < 10?"}
    C -- 예 --> D[/i 출력/]
    D --> E["i = i + 2"]
    E --> C
    C -- 아니오 --> F([끝])
```

<br>

```python
for char in "Python":
    print(char)
```

```mermaid
flowchart TD
    A([시작]) --> B["char_index = 0"]
    B --> C{"char_index < 문자열 길이?"}
    C -- 예 --> D[/"문자 출력: 'Python'[char_index]"/]
    D --> E["char_index = char_index + 1"]
    E --> C
    C -- 아니오 --> F([끝])
```

<br>

```python
colors = ["red", "green", "blue"]
for index, color in enumerate(colors):
    print(index, color)
```

```mermaid
flowchart TD
    A([시작]) --> B["index = 0"]
    B --> C{"index < len(colors)?"}
    C -- 예 --> D[/"출력: index, colors[index]"/]
    D --> E["index = index + 1"]
    E --> C
    C -- 아니오 --> F([끝])
```

<br>

```python
for i in range(3):  # 0, 1, 2
    for j in range(2):  # 0, 1
        print(f"i={i}, j={j}")
```

```mermaid
flowchart TD
    A([시작]) --> B["i = 0"]
    B --> C{"i < 3?"}
    C -- 예 --> D["j = 0"]
    D --> E{"j < 2?"}
    E -- 예 --> F[/출력: i, j/]
    F --> G["j = j + 1"]
    G --> E
    E -- 아니오 --> H["i = i + 1"]
    H --> C
    C -- 아니오 --> I([끝])
```

<br><br><br>

### (2) while 문

```python
i = 1
while i <= 5:
    print(i)
    i += 1  # i를 1씩 증가
```

```mermaid
flowchart TD
    A([시작]) --> B["i = 1"]
    B --> C{"i <= 5?"}
    C -- 예 --> D[/출력: i/]
    D --> E["i = i + 1"]
    E --> C
    C -- 아니오 --> F([끝])
```

<br>

```python
password = ""
while password != "1234":
    password = input("비밀번호를 입력하세요: ")
print("비밀번호가 올바릅니다!")
```

```mermaid
flowchart TD
    A([시작]) --> B["password = ''"]
    B --> C{"password != '1234'?"}
    C -- 예 --> D[/입력: 비밀번호를 입력하세요/]
    D --> E["password = 입력값"]
    E --> C
    C -- 아니오 --> F[/출력: 비밀번호가 올바릅니다!/]
    F --> G([끝])
```

<br>

```python
while True:
    user_input = input("종료하려면 'exit' 입력: ")
    if user_input == "exit":
        break  # 반복문 종료
```

```mermaid
flowchart TD
    A([시작]) --> B{"무한 반복 (while True)"}
    B --> C[/입력: 종료하려면 'exit' 입력/]
    C --> D{"user_input == 'exit' ?"}
    D -- 예 --> E([끝])
    D -- 아니오 --> B
```

<br><br><br>

### (3) Python에서 do-while 문 흉내내기

```python
while True:
    user_input = input("0을 입력하면 종료됩니다: ")
    if user_input == "0":
        break
```

```mermaid
flowchart TD
    A([시작]) --> B{"무한 반복 (while True)"}
    B --> C[/입력: 0을 입력하면 종료됩니다/]
    C --> D{"user_input == '0' ?"}
    D -- 예 --> E([끝])
    D -- 아니오 --> B
```

<br><br><br>

### (4) break, continue, else

```python
for i in range(10):
    if i == 5:
        break  # i가 5일 때 반복 종료
    print(i)
```

```mermaid
flowchart TD
    A([시작]) --> B["for i in range(10)"]
    B --> C{"i == 5 ?"}
    C -- 예 --> D([끝])
    C -- 아니오 --> Ei[/i/]
    E --> B
```

<br>

```python
for i in range(5):
    if i == 2:
        continue  # i가 2일 때 건너뛰고 다음 반복 실행
    print(i)
```

```mermaid
flowchart TD
    A([시작]) --> B["for i in range(5)"]
    B --> C{"i == 2 ?"}
    C -- 예 --> B
    C -- 아니오 --> D[/i/]
    D --> B
    B -->|모든 반복 완료| E([끝])
```

<br>

```python
for i in range(5):
    print(i)
else:
    print("반복문이 정상적으로 종료되었습니다.")
```

```mermaid
flowchart TD
    A([시작]) --> B["for i in range(5)"]
    B --> C[/i/]
    C --> B
    B -->|모든 반복 완료| D[/"반복문이 정상적으로 종료되었습니다."/]
    D --> E([끝])
```

<br>

```python
for i in range(5):
    if i == 3:
        break  # 반복문 중단
    print(i)
else:
    print("반복문이 정상적으로 종료되었습니다.")
```

```mermaid
flowchart TD
    A([시작]) --> B["for i in range(5)"]
    B --> C{i == 3?}
    C -- 아니오 --> D[/i/]
    D --> B
    C -- 예 --> E([끝])
    B -->|모든 반복 완료| F[/"반복문이 정상적으로 종료되었습니다."/]
    F --> E
```

<br><br><br><br><br><br>