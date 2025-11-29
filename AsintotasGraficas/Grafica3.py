import numpy as np
import matplotlib.pyplot as plt

alpha = 1  # puedes cambiar α
def elu(x, alpha=alpha):
    return np.where(x >= 0, x, alpha*(np.exp(x)-1))

x = np.linspace(-5, 5, 400)
y = elu(x, alpha)

plt.figure(figsize=(6,4))
plt.plot(x, y, label=r'$f(x)=ELU(x)$')
plt.axhline(0, color='green', linestyle='--', label='Asíntota y= -α')
plt.title('Función de Activación ELU')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)
plt.show()
