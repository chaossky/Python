import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

# =====================================
# 포물선 설정
# =====================================

p = 1.0

focus = np.array([0, p])
directrix_y = -p

# =====================================
# 포물선 곡선 생성
# =====================================

x_curve = np.linspace(-6, 6, 500)
y_curve = x_curve**2 / (4 * p)

# =====================================
# Figure 생성
# =====================================

fig, ax = plt.subplots(figsize=(10, 8))
plt.subplots_adjust(bottom=0.25)

# 포물선
ax.plot(
    x_curve,
    y_curve,
    color='blue',
    linewidth=2,
    label='Parabola'
)

# 준선
ax.axhline(
    directrix_y,
    color='green',
    linestyle='--',
    linewidth=2,
    label='Directrix'
)

# 초점
ax.scatter(
    focus[0],
    focus[1],
    color='red',
    s=120,
    label='Focus'
)

# =====================================
# 초기 점
# =====================================

x0 = 2.0
y0 = x0**2 / (4 * p)

# 포물선 위 점
point, = ax.plot(
    x0,
    y0,
    'ko',
    markersize=8
)

# 점 -> 초점
focus_line, = ax.plot(
    [x0, focus[0]],
    [y0, focus[1]],
    color='red',
    linewidth=2,
    label='PF'
)

# 점 -> 준선
directrix_line, = ax.plot(
    [x0, x0],
    [y0, directrix_y],
    color='green',
    linewidth=2,
    label='PD'
)

# =====================================
# 점 옆 좌표 표시
# =====================================

coord_text = ax.text(
    x0 + 0.25,
    y0 + 0.25,
    "",
    fontsize=10,
    bbox=dict(
        facecolor="white",
        alpha=0.8,
        edgecolor="black"
    )
)

# =====================================
# 거리 정보 출력
# =====================================

info_text = ax.text(
    -6.5,
    8.0,
    "",
    fontsize=11,
    bbox=dict(
        facecolor="wheat",
        alpha=0.7
    )
)

# =====================================
# 그래프 설정
# =====================================

ax.set_xlim(-7, 7)
ax.set_ylim(-2, 10)

ax.set_aspect('equal')
ax.grid(True)

ax.set_xlabel("x")
ax.set_ylabel("y")

ax.set_title(
    "Parabola from the Focus-Directrix Definition"
)

ax.legend(loc="upper right")

# =====================================
# 슬라이더
# =====================================

slider_ax = plt.axes([0.2, 0.1, 0.6, 0.03])

slider = Slider(
    ax=slider_ax,
    label="Point x",
    valmin=-6,
    valmax=6,
    valinit=x0
)

# =====================================
# 업데이트 함수
# =====================================

def update(val):

    x = slider.val
    y = x**2 / (4 * p)

    # 점 이동
    point.set_data([x], [y])

    # 초점 연결선
    focus_line.set_data(
        [x, focus[0]],
        [y, focus[1]]
    )

    # 준선 연결선
    directrix_line.set_data(
        [x, x],
        [y, directrix_y]
    )

    # 거리 계산
    d_focus = np.sqrt(
        (x - focus[0])**2 +
        (y - focus[1])**2
    )

    d_directrix = abs(y - directrix_y)

    diff = abs(d_focus - d_directrix)

    # 좌표 표시
    coord_text.set_position(
        (x + 0.25, y + 0.25)
    )

    coord_text.set_text(
        f"P({x:.2f}, {y:.2f})"
    )

    # 정보 표시
    info_text.set_text(
        f"Point P = ({x:.4f}, {y:.4f})\n\n"
        f"PF = {d_focus:.6f}\n"
        f"PD = {d_directrix:.6f}\n\n"
        f"|PF - PD| = {diff:.12f}"
    )

    fig.canvas.draw_idle()

# 초기 표시
update(x0)

slider.on_changed(update)

plt.show()