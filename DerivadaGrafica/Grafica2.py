import numpy as np
import matplotlib.pyplot as plt

# Dominio de la función
x = np.linspace(0.1, 6, 400)
f = 1/np.sqrt(x)
f_prime = -1/(2*x*np.sqrt(x))

# Rectas tangentes
y_tan1 = -0.5*x + 1.5
y_tan2 = -1/16*x + 3/8

plt.figure(figsize=(8,6))
plt.plot(x, f, label='f(x) = 1/sqrt(x)', color='blue')
plt.plot(x, f_prime, label="f'(x) = -1/(2x√x)", color='green')
plt.plot(x, y_tan1, '--', label='Tangente en (1,1)', color='red')
plt.plot(x, y_tan2, '--', label='Tangente en (4,1/2)', color='orange')
plt.scatter([1,4],[1,1/2], color='black', zorder=5)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Función, derivada y tangentes')
plt.legend()
plt.grid(True)
plt.show()
