import numpy as np
import matplotlib.pyplot as plt

# Parábola
x = np.linspace(-1, 5, 400)
y = 4*x - x**2

# Tangente
y_tan = 2*x + 1

plt.figure(figsize=(8,6))
plt.plot(x, y, label="Parábola y=4x-x^2", color="blue")
plt.plot(x, y_tan, label="Tangente en (1,3)", color="red", linestyle="--")
plt.scatter(1, 3, color="green", zorder=5, label="Punto (1,3)")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Parábola y recta tangente")
plt.legend()
plt.grid(True)
plt.show()
