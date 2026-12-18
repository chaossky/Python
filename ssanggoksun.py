
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(-2, 2, 500)

x1 = 2 * np.cosh(t)
y1 = np.sinh(t)

x2 = -2 * np.cosh(t)
y2 = np.sinh(t)

plt.plot(x1, y1)
plt.plot(x2, y2)

plt.title("Hyperbola")
plt.axis('equal')
plt.grid(True)
plt.show()