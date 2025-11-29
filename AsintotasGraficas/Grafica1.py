import numpy as np
import matplotlib.pyplot as plt

# Definición de la función sigmoide
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# Rango de valores para x
x = np.linspace(-10, 10, 400)
y = sigmoid(x)

# Gráfica
plt.figure(figsize=(6,4))
plt.plot(x, y, label=r'$f(x)=\frac{1}{1+e^{-x}}$', color='darkblue')
plt.axhline(0, color='red', linestyle='--', label='Asíntota y=0')
plt.axhline(1, color='green', linestyle='--', label='Asíntota y=1')
plt.title('Función de Activación Sigmoide')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)
plt.show()
