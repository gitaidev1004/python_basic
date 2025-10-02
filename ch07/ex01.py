import numpy as np

# (1) 다차원 배열 생성
arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([[1, 2], [3, 4]])
print("1차원 배열:", arr1)
print("2차원 배열:\n", arr2)

# (2) 배열 연산
arr3 = np.array([10, 20, 30])
arr4 = np.array([1, 2, 3])
print("배열 덧셈:", arr3 + arr4)
print("배열 곱셈:", arr3 * arr4)

# (3) 브로드캐스팅
print("브로드캐스팅 예시:", arr3 + 5)

# (4) 수학 함수
print("사인값:", np.sin(arr3))
print("로그값:", np.log(arr4))

# (5) 인덱싱 및 슬라이싱
arr5 = np.array([10, 20, 30, 40, 50])
print("첫 번째 값:", arr5[0])
print("슬라이싱 [1:4]:", arr5[1:4])

# (6) 배열의 형상 변경
arr6 = np.arange(1, 7)  # 1부터 6까지 배열 생성
reshaped = arr6.reshape(2, 3)
print("원래 배열:", arr6)
print("2행 3열로 변환:\n", reshaped)

# (7) 통계 함수
arr7 = np.array([1, 2, 3, 4, 5])
print("평균:", np.mean(arr7))
print("분산:", np.var(arr7))
print("최댓값:", np.max(arr7))
print("최솟값:", np.min(arr7))

# (8) 난수 생성
rand_arr = np.random.randint(1, 100, size=10)
print("난수 배열:", rand_arr)

# (9) 실제 데이터 분석 예제: 간단한 평균 점수 계산
scores = np.array([78, 85, 92, 67, 88, 90, 76])
print("시험 점수 평균:", np.mean(scores))
print("시험 점수 표준편차:", np.std(scores))
