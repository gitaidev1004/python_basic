import seaborn as sns
import matplotlib.pyplot as plt

# Seaborn 기본 스타일 설정
sns.set(style="whitegrid")
plt.rc('font', family='Malgun Gothic')  # 한글 폰트 설정 (윈도우: 맑은 고딕)

# 예시 데이터 로드
tips = sns.load_dataset("tips")

# (1) 간단한 데이터 시각화
sns.lineplot(x="total_bill", y="tip", data=tips)
plt.title("기본 선 그래프")
plt.show()

# (2) 다양한 차트 종류
# ① 선 그래프
sns.lineplot(x="total_bill", y="tip", data=tips)
plt.title("선 그래프")
plt.show()

# ② 막대 그래프
sns.barplot(x="day", y="total_bill", data=tips)
plt.title("막대 그래프")
plt.show()

# ③ 산점도
sns.scatterplot(x="total_bill", y="tip", data=tips)
plt.title("산점도")
plt.show()

# ④ 히트맵 (숫자형 데이터만 선택)
corr = tips.select_dtypes(include=["number"]).corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("히트맵")
plt.show()

# ⑤ 상자 그래프
sns.boxplot(x="day", y="total_bill", data=tips)
plt.title("상자 그래프")
plt.show()

# ⑥ 카운트 플롯
sns.countplot(x="day", data=tips)
plt.title("카운트 플롯")
plt.show()

# ⑦ 페어플롯
sns.pairplot(tips, diag_kind="kde")
plt.suptitle("페어플롯", y=1.02)
plt.show()

# (3) 색상 및 스타일
sns.set_palette("Blues")
sns.barplot(x="day", y="total_bill", data=tips)
plt.title("색상 팔레트 적용")
plt.show()

# (4) 범례 및 라벨링
sns.scatterplot(x="total_bill", y="tip", hue="sex", data=tips)
plt.xlabel("Total Bill")
plt.ylabel("Tip Amount")
plt.title("Total Bill vs Tip")
plt.legend(title="Gender")
plt.show()

# (5) 상관 관계 시각화 (중복 제거 + 개선)
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("상관 관계 히트맵")
plt.show()

# (6) 카테고리 데이터 처리
sns.violinplot(x="day", y="total_bill", data=tips)
plt.title("바이올린 플롯")
plt.show()

sns.countplot(x="sex", data=tips)
plt.title("성별 카운트 플롯")
plt.show()

# (7) 회귀 분석 시각화
sns.regplot(x="total_bill", y="tip", data=tips)
plt.title("회귀 분석 그래프")
plt.show()