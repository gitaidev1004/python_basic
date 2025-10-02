import openpyxl
from openpyxl.styles import Font, Alignment
import pandas as pd

# (1) 새 엑셀 파일 생성 및 시트 생성
wb = openpyxl.Workbook()
sheet = wb.active
sheet.title = "직원정보"

# (2) 헤더 작성
sheet['A1'] = "이름"
sheet['B1'] = "부서"
sheet['C1'] = "나이"

# (3) 데이터 입력
data = [
    ["송미선", "영업팀", 28],
    ["이초연", "개발팀", 31],
    ["김기태", "인사팀", 26],
]
for row in data:
    sheet.append(row)

# (4) 스타일 지정
sheet['A1'].font = Font(bold=True, color="0000FF")
sheet['A1'].alignment = Alignment(horizontal='center')
sheet['B1'].font = Font(bold=True, color="0000FF")
sheet['C1'].font = Font(bold=True, color="0000FF")

# (5) 저장
wb.save("employees.xlsx")

# (6) pandas로 읽기/쓰기
df = pd.read_excel("employees.xlsx")
print("Pandas로 읽은 데이터:\n", df)

# 데이터 수정 및 저장
df['나이'] = df['나이'] + 1
df.to_excel("employees_updated.xlsx", index=False)