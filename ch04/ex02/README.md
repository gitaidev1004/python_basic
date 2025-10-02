## 4.2 조건문

### (1) if 문

```python
age = 18
if age >= 18:  # age가 18 이상이면 실행
    print("성인입니다.")
```

```mermaid
flowchart TD
    A([시작]) --> B[변수 age = 18]
    B --> C{age >= 18}
    C -- 예 --> D[/성인입니다./]
    D --> F([종료])
```

<br><br><br>

### (2) if-else 문

```python
age = 16
if age >= 18:
    print("성인입니다.")
else:
    print("미성년자입니다.")
```

```mermaid
flowchart TD
    A([시작]) --> B[변수 age = 16]
    B --> C{age >= 18}
    C -- 예 --> D[/성인입니다./]
    C -- 아니오 --> E[/미성년자입니다./]
    D --> F([종료])
    E --> F([종료])
```

<br><br><br>

### (3) if-elif-else 문

```python
score = 85
if score >= 90:
    print("A 학점입니다.")
elif score >= 80:
    print("B 학점입니다.")
elif score >= 70:
    print("C 학점입니다.")
else:
    print("F 학점입니다.")
```

```mermaid
flowchart TD
    A([시작]) --> B[score = 85]
    B --> C{score >= 90}
    C -- 예 --> D[/A 학점입니다./]
    C -- 아니오 --> E{score >= 80?}
    E -- 예 --> F[/B 학점입니다./]
    E -- 아니오 --> G{score >= 70?}
    G -- 예 --> H[/C 학점입니다./]
    G -- 아니오 --> I[/F 학점입니다./]
    D --> J([종료])
    F --> J([종료])
    H --> J([종료])
    I --> J([종료])
```

<br><br><br>

### (4) 중첩 if 문

```python
age = 20
is_student = True
if age >= 18:
    if is_student:
        print("성인이지만 학생입니다.")
    else:
        print("성인입니다.")
else:
    print("미성년자입니다.")
```

```mermaid
flowchart TD
    A([시작]) --> B[age = 20, is_student = True]
    B --> C{age >= 18?}
    C -- 예 --> D{is_student?}
    C -- 아니오 --> E[/미성년자입니다./]
    D -- 예 --> F[/성인이지만 학생입니다./]
    D -- 아니오 --> G[/성인입니다./]
    E --> H([끝])
    F --> H([끝])
    G --> H([끝])
```

<br>

```python
age = 20
is_student = True
if age >= 18:
    if is_student:
        print("성인이지만 학생입니다.")
    else:
        print("성인입니다.")
else:
    print("미성년자입니다.")
```

```mermaid
flowchart TD
    A([시작]) --> B[age = 20, is_student = True]
    B --> C{age >= 18 and is_student}
    C -- 예 --> D[/성인이지만 학생입니다./]
    C -- 아니오 --> E[/조건 불만족/]
    D --> F([끝])
    E --> F([끝])
```

<br><br><br>

### (5) if 문에서 다양한 조건 사용하기

```python
num = 10
if num == 10:                                # num이 10과 같으면
    print("10입니다.")
if num != 5:                                 # num이 5와 다르면
    print("5가 아닙니다.")
if num > 5:                                  # num이 5보다 크면
    print("5보다 큽니다.")
```

```mermaid
flowchart TD
    A([시작]) --> B[num = 10]
    
    B --> C{num == 10}
    C -- 예 --> D[/10입니다./]
    C -- 아니오 --> E[다음 조건]
    
    D --> E
    E --> F{num != 5}
    F -- 예 --> G[/5가 아닙니다./]
    F -- 아니오 --> H[다음 조건]
    
    G --> H
    H --> I{num > 5}
    I -- 예 --> J[/5보다 큽니다./]
    I -- 아니오 --> K([끝])
    
    J --> K
```

<br>

```python
fruit = "apple"
if fruit in ["apple", "banana", "cherry"]:
    print("과일 리스트에 포함됨")
```

```mermaid
flowchart TD
    A([시작]) --> B["fruit = 'apple'"]
    
    B --> C{"fruit in ['apple', 'banana', 'cherry']"}
    C -- 예 --> D[/과일 리스트에 포함됨/]
    C -- 아니오 --> E[다음 없음]
    
    D --> F([끝])
    E --> F
```

<br><br><br>

### (6) 조건문 한 줄로 표현

```python
age = 20
status = "성인" if age >= 18 else "미성년자"
print(status)
```

```mermaid
flowchart TD
    A([시작]) --> B[age = 20]
    
    B --> C{age >= 18}
    C -- 예 --> D["status = '성인'"]
    C -- 아니오 --> E["status = '미성년자'"]
    
    D --> F[/"status"/]
    E --> F
    F --> G([끝])
```

<br><br><br>

### (7) match-case 문

```python
grade = "B"
match grade:
    case "A":
        print("최고 점수입니다!")
    case "B":
        print("좋은 점수입니다.")
    case "C":
        print("괜찮은 점수입니다.")
    case _:
        print("다시 노력하세요!")
```

```mermaid
flowchart TD
    A([시작]) --> B1
    B1["grade = 'B'"] --> C1{grade 값 확인}
    
    C1 -- "A" --> D1[/최고 점수입니다!/]
    C1 -- "B" --> E1[/좋은 점수입니다!/]
    C1 -- "C" --> F1[/괜찮은 점수입니다!/]
    C1 -- 기타 --> G1[/다시 노력하세요!/]
    
    D1 --> H([끝])
    E1 --> H
    F1 --> H
    G1 --> H
```

<br><br><br><br><br><br>