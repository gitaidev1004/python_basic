import pandas as pd
import numpy as np

# (1) Series와 DataFrame
s = pd.Series([1, 2, 3, 4], index=['a', 'b', 'c', 'd'])
print("Series:\n", s)

data = {'Name': ['김기태', '송미선', '이초연'],
        'Age': [25, 30, 35],
        'City': ['서울', '부산', '인천']}
df = pd.DataFrame(data)
print("DataFrame:\n", df)

# (2) 데이터 입출력
df.to_csv("output.csv", index=False)  # CSV 저장
df_loaded = pd.read_csv("output.csv")  # CSV 불러오기
print("CSV 불러오기:\n", df_loaded)

df.to_excel("output.xlsx", index=False)  # 엑셀 저장
df_loaded_excel = pd.read_excel("output.xlsx")  # 엑셀 불러오기
print("엑셀 불러오기:\n", df_loaded_excel)

# (3) 데이터 탐색
print("head():\n", df.head())
print("tail():\n", df.tail())
print("shape:", df.shape)
print("describe():\n", df.describe())

# (4) 데이터 선택과 필터링
print("Name 열 선택:\n", df['Name'])
print("Age > 30 조건 필터링:\n", df[df['Age'] > 30])
print("loc 첫 번째 행:\n", df.loc[0])
print("iloc 첫 번째 행:\n", df.iloc[0])

# (5) 정렬과 그룹화
df_sorted = df.sort_values(by='Age', ascending=False)
print("Age 기준 내림차순 정렬:\n", df_sorted)

grouped = df.groupby('City').mean(numeric_only=True)
print("City별 평균:\n", grouped)

# (6) 결측치 처리
df_nan = pd.DataFrame({'A': [1, np.nan, 3], 'B': [4, 5, np.nan]})
print("결측치 여부:\n", df_nan.isnull())
print("결측치 제거:\n", df_nan.dropna())
print("결측치 채우기:\n", df_nan.fillna(0))

# (7) 데이터 변형
df['Salary'] = [50000, 60000, 70000]
print("Salary 열 추가:\n", df)
df = df.drop('City', axis=1)
print("City 열 삭제:\n", df)
df['Age'] = df['Age'].astype(float)
print("Age 열을 float로 변환:\n", df)

# (8) 병합 및 연결
df1 = pd.DataFrame({'ID': [1, 2, 3], 'Name': ['김기태', '송미선', '이초연']})
df2 = pd.DataFrame({'ID': [1, 2, 3], 'Age': [25, 30, 35]})
merged_df = pd.merge(df1, df2, on='ID')
print("병합된 DataFrame:\n", merged_df)

df_combined = pd.concat([df1, df2], axis=1)
print("연결된 DataFrame:\n", df_combined)

# (9) 시간 데이터 처리
date_df = pd.DataFrame({'Date': ['2024-01-01', '2024-05-10', '2024-09-30']})
date_df['Date'] = pd.to_datetime(date_df['Date'])
print("연도 추출:\n", date_df['Date'].dt.year)