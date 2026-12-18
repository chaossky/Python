import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ==========================
# 운동 방정식
# ==========================
def dv(omega, theta, t, g, length, q, fd, dr):

    dtheta = omega

    domega = (
        -(g / length) * np.sin(theta)
        - q * omega
        + fd * np.sin(dr * t)
    )

    return domega, dtheta


# ==========================
# 적분
# ==========================
def simulate(
    theta0,
    omega0,
    length,
    dt,
    q,
    fd,
    dr,
    method=3,
):

    g = 9.8

    period = 2 * np.pi / np.sqrt(g / length)

    nmax = 5000

    theta = [theta0]
    omega = [omega0]
    time = [0]

    for i in range(1, nmax):

        t = time[-1]
        th = theta[-1]
        om = omega[-1]

        t_new = t + dt

        # Euler
        if method == 1:

            dom, dth = dv(
                om, th, t,
                g, length, q, fd, dr
            )

            om_new = om + dt * dom
            th_new = th + dt * dth

        # Euler-Cromer
        elif method == 2:

            dom, dth = dv(
                om, th, t,
                g, length, q, fd, dr
            )

            om_new = om + dt * dom
            th_new = th + dt * om_new

        # RK2
        elif method == 3:

            dom1, dth1 = dv(
                om, th, t,
                g, length, q, fd, dr
            )

            om_mid = om + 0.5 * dt * dom1
            th_mid = th + 0.5 * dt * dth1
            t_mid = t + 0.5 * dt

            dom2, dth2 = dv(
                om_mid,
                th_mid,
                t_mid,
                g,
                length,
                q,
                fd,
                dr,
            )

            om_new = om + dt * dom2
            th_new = th + dt * dth2

        else:
            raise ValueError("method must be 1,2,3")

        time.append(t_new)
        theta.append(th_new)
        omega.append(om_new)

        if t_new > 10 * period:
            break

    return (
        np.array(time),
        np.array(theta),
        np.array(omega),
    )


# ==========================
# 애니메이션
# ==========================
def animate_pendulum(time, theta, length):

    x = length * np.sin(theta)
    y = -length * np.cos(theta)

    fig, ax = plt.subplots(figsize=(6, 6))

    ax.set_aspect("equal")

    margin = 0.2 * length

    ax.set_xlim(
        -length - margin,
        length + margin
    )

    ax.set_ylim(
        -length - margin,
        length + margin
    )

    ax.grid(True)

    line, = ax.plot(
        [],
        [],
        lw=3
    )

    bob, = ax.plot(
        [],
        [],
        "ro",
        markersize=15
    )

    time_text = ax.text(
        0.02,
        0.95,
        "",
        transform=ax.transAxes
    )

    def init():

        line.set_data([], [])
        bob.set_data([], [])

        return line, bob, time_text

    def update(frame):

        line.set_data(
            [0, x[frame]],
            [0, y[frame]]
        )

        bob.set_data(
            [x[frame]],
            [y[frame]]
        )

        time_text.set_text(
            f"t = {time[frame]:.2f} s"
        )

        return line, bob, time_text

    ani = FuncAnimation(
        fig,
        update,
        frames=len(time),
        init_func=init,
        interval=20,
        blit=True
    )

    plt.title("Nonlinear Pendulum")
    plt.show()


# ==========================
# 실행
# ==========================
if __name__ == "__main__":

    theta0 = np.pi / 2      # 초기각 60도
    omega0 = 0.0
    length = 1.0

    dt = 0.01

    q = 0.05       # 감쇠
    fd = 0.0       # 외력
    dr = 0.0

    t, th, om = simulate(
        theta0,
        omega0,
        length,
        dt,
        q,
        fd,
        dr,
        method=3
    )

    animate_pendulum(
        t,
        th,
        length
    )