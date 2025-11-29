import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
from scipy.special import erf

# --- Definiciones de GELU en sus tres formas ---

# (2) Definición con la CDF de la normal estándar Φ(x)
def gelu_cdf(x):
    return x * norm.cdf(x)

# (3) Definición con la función error erf(x)
def gelu_erf(x):
    return 0.5 * x * (1 + erf(x / np.sqrt(2)))

# (4) Aproximación con la tangente hiperbólica (Hendrycks & Gimpel, 2016)
def gelu_tanh(x):
    return 0.5 * x * (1 + np.tanh(np.sqrt(2 / np.pi) * (x + 0.044715 * x**3)))

# --- Dominio ---
x = np.linspace(-5, 5, 400)

# --- Evaluación ---
y1 = gelu_cdf(x)
y2 = gelu_erf(x)
y3 = gelu_tanh(x)

# --- Gráfica ---
plt.figure(figsize=(8, 5))
plt.plot(x, y1, 'r-', label='(2) x·Φ(x)')
plt.plot(x, y2, 'b--', label='(3) ½x[1+erf(x/√2)]')
plt.plot(x, y3, 'g-.', label='(4) Aproximación con tanh')

plt.title("Comparación de las tres formas de la función GELU(x)")
plt.xlabel("x")
plt.ylabel("GELU(x)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.show()
