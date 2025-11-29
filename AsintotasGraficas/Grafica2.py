import numpy as np
import matplotlib.pyplot as plt

# Definición de la función tanh
def tanh(x):
    return np.tanh(x)

x = np.linspace(-5, 5, 400)
y = tanh(x)

# Gráfica
plt.figure(figsize=(6,4))
plt.plot(x, y, color='darkblue', label=r'$f(x)=\tanh(x)$')
plt.axhline(1, color='green', linestyle='--', label='Asíntota y=1')
plt.axhline(-1, color='red', linestyle='--', label='Asíntota y=-1')
plt.title('Función de Activación Hiperbólica (tanh)')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)
plt.show()
