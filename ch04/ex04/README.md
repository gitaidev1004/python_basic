## 4.4 내포문

### (1) 리스트 내포 (List Comprehension)

```python
numbers = [i for i in range(5)]
print(numbers)
```

```mermaid
flowchart TD
    A([시작]) --> B["리스트 컴프리헨션 실행<br/>numbers = [i for i in range(5)]"]
    B --> C[/numbers/]
    C --> D([종료])
```

<br>

```python
squares = [i**2 for i in range(1, 6)]
print(squares)
```

```mermaid
flowchart TD
    A([시작]) --> B["리스트 컴프리헨션 실행<br/>numbers = [i**2 for i in range(1, 6)]"]
    B --> C[/numbers/]
    C --> D([종료])
```

<br>

```python
words = ["python", "java", "c++"]
upper_words = [word.upper() for word in words]
print(upper_words)
```

```mermaid
flowchart TD
    A([시작]) --> B["리스트 초기화<br/>words = ['python', 'java', 'c++']"]
    B --> C["리스트 컴프리헨션 실행<br/>upper_words = [word.upper() for word in words]"]
    C --> D[/upper_words/]
    D --> E([종료])
```

<br><br><br>

### (2) 리스트 내포 + 조건문 (if)

```python
evens = [i for i in range(10) if i % 2 == 0]
print(evens)
```

```mermaid
flowchart TD
    A([시작]) --> B["range(10)으로 0부터 9까지 생성"]
    B --> C{"각 i에 대해<br/>i % 2 == 0 ?"}
    C -- 예 --> D["i를 evens 리스트에 추가"]
    C -- 아니오 --> E["다음 i 확인"]
    D --> E
    E --> F{"모든 i 확인 완료?"}
    F -- 아니오 --> C
    F -- 예 --> G[/evens/]
    G --> H([종료])
```

<br>

```python
fruits = ["apple", "banana", "cherry", "avocado"]
a_fruits = [fruit for fruit in fruits if fruit.startswith("a")]
print(a_fruits)
```

```mermaid
flowchart TD
    A([시작]) --> B["fruits 리스트 생성: ['apple','banana','cherry','avocado']"]
    B --> C{"각 fruit에 대해<br/>fruit.startswith('a') ?"}
    C -- 예 --> D["fruit를 a_fruits 리스트에 추가"]
    C -- 아니오 --> E["다음 fruit 확인"]
    D --> E
    E --> F{"모든 fruit 확인 완료?"}
    F -- 아니오 --> C
    F -- 예 --> G[/a_fruits/]
    G --> H([종료])
```

<br><br><br>

### (3) 리스트 내포 + if-else

```python
numbers = [i if i % 2 == 0 else i**2 for i in range(10)]
print(numbers)
```

```mermaid
flowchart TD
    A([시작]) --> B["numbers 리스트 생성: 빈 리스트"]
    B --> C["i=0 부터 9까지 반복"]
    C --> D{"i % 2 == 0 ?"}
    D -- 예 --> E["i를 numbers에 추가"]
    D -- 아니오 --> F["i**2를 numbers에 추가"]
    E --> G[i 증가]
    F --> G[i 증가]
    G --> C
    C --> H[/numbers/]
    H --> I([종료])

```

<br><br><br>

### (4) 리스트 내포 + 중첩 for 문

```python
multiplication_table = [f"{i}x{j}={i*j}" for i in range(2, 4) for j in range(1, 4)]
print(multiplication_table)
```

```mermaid
flowchart TD
    A([시작]) --> B[multiplication_table 리스트 생성: 빈 리스트]
    B --> C[i=2 부터 3까지 반복]
    C --> D[j=1 부터 3까지 반복]
    D --> E["문자열 f'{i}x{j}={i*j}' 생성 후 리스트에 추가"]
    E --> F[j 증가]
    F --> D
    D --> G[i 증가]
    G --> C
    C --> H[/multiplication_table/]
    H --> I([종료])
```

<br>

```python
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat_list = [num for row in matrix for num in row]
print(flat_list)
```

```mermaid
flowchart TD
    A([시작]) --> B[matrix 2차원 리스트 정의]
    B --> C[flat_list 리스트 생성: 빈 리스트]
    C --> D[row in matrix 반복]
    D --> E[num in row 반복]
    E --> F[flat_list에 num 추가]
    F --> G[num 반복 종료 후 다음 num]
    G --> H[row 반복 종료 후 다음 row]
    H --> I[/flat_list/]
    I --> J([종료])
```

<br><br><br>

### (5) 튜플 내포 (Tuple Comprehension)

```python
numbers_tuple = tuple(i for i in range(5))
print(numbers_tuple)
```

```mermaid
flowchart TD
    A([시작]) --> B["numbers_tuple 튜플 생성: tuple(i for i in range(5))"]
    B --> C[/numbers_tuple/]
    C --> D([종료])
```

<br>

```python
numbers_gen = (i for i in range(5))
print(numbers_gen)  # <generator object>
print(tuple(numbers_gen))  # 튜플로 변환
```

```mermaid
flowchart TD
    A([시작]) --> B["numbers_gen 제너레이터 생성: (i for i in range(5))"]
    B --> C[/numbers_gen/]
    C --> D["tuple(numbers_gen) 변환"]
    D --> E["tuple(numbers_gen)"]
    E --> F([종료])
```

<br><br><br>