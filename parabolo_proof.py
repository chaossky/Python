import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

# -------------------
# 기본 설정
# -------------------
p = 1.0

focus = np.array([0, p])

# 포물선
x_curve = np.linspace(-6, 6, 500)
y_curve = x_curve**2 / (4 * p)

fig, ax = plt.subplots(figsize=(8, 8))
plt.subplots_adjust(bottom=0.25)

# 포물선
ax.plot(x_curve, y_curve, 'b', label='Parabola')

# 준선
ax.axhline(-p, color='green', ls='--', label='Directrix')

# 초점
ax.scatter(0, p, color='red', s=100, label='Focus')

# 초기 점
x0 = 2
y0 = x0**2/(4*p)

point, = ax.plot(x0, y0, 'ko')

# 초점 연결선
focus_line, = ax.plot(
    [x0, focus[0]],
    [y0, focus[1]],
    'r'
)

# 준선 수선
directrix_line, = ax.plot(
    [x0, x0],
    [y0, -p],
    'g'
)

text = ax.text(
    -5,
    max(y_curve)*0.9,
    ''
)

ax.set_xlim(-7, 7)
ax.set_ylim(-2, 10)

ax.set_aspect('equal')
ax.grid(True)
ax.legend()

# -------------------
# 슬라이더
# -------------------
slider_ax = plt.axes([0.2, 0.1, 0.6, 0.03])

slider = Slider(
    slider_ax,
    'x',
    -6,
    6,
    valinit=x0
)

# -------------------
# 업데이트 함수
# -------------------
def update(val):

    x = slider.val
    y = x**2/(4*p)

    point.set_data([x], [y])

    focus_line.set_data(
        [x, focus[0]],
        [y, focus[1]]
    )

    directrix_line.set_data(
        [x, x],
        [y, -p]
    )

    d_focus = np.sqrt(
        (x-focus[0])**2 +
        (y-focus[1])**2
    )

    d_directrix = y+p

    text.set_text(
        f'PF = {d_focus:.5f}\n'
        f'Directrix distance = {d_directrix:.5f}\n'
        f'Difference = {abs(d_focus-d_directrix):.10f}'
    )

    fig.canvas.draw_idle()

slider.on_changed(update)

update(x0)

plt.show()