import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import rc

# 윈도우 한글 폰트 설정 (돋움체)
plt.rc('font', family='Malgun Gothic')
plt.rc('axes', unicode_minus=False)

# (1) 기본 플로팅
x = [1, 2, 3, 4, 5]
y = [i**2 for i in x]  # [1, 4, 9, 16, 25]
plt.figure(figsize=(6,4))
plt.plot(x, y)
plt.title("기본 플로팅 예제")
plt.show()

# (2) 다양한 차트 종류
categories = ['A', 'B', 'C', 'D']
values = [3, 7, 2, 5]

# ① 선 그래프
plt.plot(x, y, label="Line")
plt.title("선 그래프")
plt.xlabel("X축")
plt.ylabel("Y축")
plt.legend()
plt.show()

# ② 막대 그래프
plt.bar(categories, values, color="skyblue")
plt.title("막대 그래프")
plt.show()

# ③ 산점도
plt.scatter(x, y, color="red")
plt.title("산점도")
plt.show()

# ④ 히스토그램
data = [1,2,2,3,3,3,4,4,4,4]
plt.hist(data, bins=4, color="orange", edgecolor="black")
plt.title("히스토그램")
plt.show()

# ⑤ 파이 차트
labels = ['A','B','C']
sizes = [10,20,30]
plt.pie(sizes, labels=labels, autopct="%1.1f%%")
plt.title("파이 차트")
plt.show()

# (3) 서브플롯
fig, axs = plt.subplots(2,1,figsize=(6,6))
axs[0].plot(x,y)
axs[1].bar(categories, values)
plt.suptitle("서브플롯 예제")
plt.show()

# (4) 그래프 커스터마이징
plt.plot(x,y,color="red",linestyle="--",marker="o")
plt.title("커스터마이징 그래프")
plt.xlabel("X축")
plt.ylabel("Y축")
plt.grid(True)
plt.show()

# (5) 축 설정
plt.plot(x,y)
plt.xlim(0,6)
plt.ylim(0,30)
plt.xticks([1,2,3,4,5])
plt.yticks([1,5,10,15,20,25])
plt.title("축 설정 예제")
plt.show()

# (6) 색상과 스타일
plt.plot(x,y,color="green",linestyle="-",linewidth=2,marker="o",markerfacecolor="yellow")
plt.title("스타일 예제")
plt.show()

# (7) 3D 플로팅
z = [10,20,30,40,50]
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.scatter(x,y,z, color="purple")
ax.set_title("3D 산점도")
plt.show()

# (8) 주석 추가
plt.plot(x,y)
plt.annotate("꼭짓점", xy=(5,25), xytext=(4,20), arrowprops=dict(facecolor="black", arrowstyle="->"))
plt.title("주석 달기")
plt.show()

# (9) 이미지 표시
img = np.random.rand(10,10)  # 랜덤 이미지
plt.imshow(img, cmap="gray")
plt.title("랜덤 이미지 표시")
plt.show()
