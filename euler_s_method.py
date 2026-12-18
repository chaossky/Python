import numpy as np
import matplotlib.pyplot as plt

def f(x, y):
    return np.exp(x)

def euler_method(f, x0, y0, h, n):
    x_values = [x0]
    y_values = [y0]

    x = x0
    y = y0

    for _ in range(n):
        y = y + h * f(x, y)
        x = x + h

        x_values.append(x)
        y_values.append(y)

    return np.array(x_values), np.array(y_values)

x, y = euler_method(f, 0, 1, 0.1, 30)

# 정확해: y = e^x
x_exact = np.linspace(0, 3, 500)
y_exact = np.exp(x_exact)

plt.plot(x, y, 'o-', label='Euler')
plt.plot(x_exact, y_exact, label='Exact')
plt.legend()
plt.grid()
plt.show()