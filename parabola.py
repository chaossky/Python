import numpy as np
import matplotlib.pyplot as plt

# ------------------
# 초점과 준선 정의
# ------------------
focus = np.array([0, 1])  # (0,1)
directrix_y = -1          # y = -1

# ------------------
# 평면상의 점들 생성
# ------------------
x = np.linspace(-5, 5, 1000)
y = np.linspace(-1, 8, 1000)

X, Y = np.meshgrid(x, y)

# ------------------
# 초점까지 거리
# ------------------
dist_focus = np.sqrt(
    (X - focus[0])**2 +
    (Y - focus[1])**2
)

# ------------------
# 준선까지 거리
# ------------------
dist_directrix = np.abs(Y - directrix_y)

# ------------------
# 거리 차이
# ------------------
Z = dist_focus - dist_directrix

# ------------------
# 거리 차이가 0인 등고선 = 포물선
# ------------------
plt.figure(figsize=(8, 6))

plt.contour(
    X, Y, Z,
    levels=[0],
    colors='blue',
    linewidths=2
)

# 초점 표시
plt.scatter(
    focus[0], focus[1],
    color='red',
    s=100,
    label='Focus'
)

# 준선 표시
plt.axhline(
    directrix_y,
    color='green',
    linestyle='--',
    label='Directrix'
)

plt.axis('equal')
plt.grid(True)
plt.legend()
plt.title("Parabola from Focus-Directrix Definition")
plt.xlabel("x")
plt.ylabel("y")

plt.show()