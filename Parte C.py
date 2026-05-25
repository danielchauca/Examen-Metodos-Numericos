import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

# Datos experimentales
f = np.array([
100,120,145,170,200,235,270,310,355,405,
460,520,585,655,730,810,895,985,1080,1180,
1290,1410,1540,1680,1830,1990,2160,2340,2530,2730
])

Z = np.array([
152.3,149.1,146.8,144.9,142.0,139.5,137.9,136.1,134.8,133.6,
132.7,131.9,131.4,131.1,130.9,131.0,131.3,131.9,132.7,133.8,
135.2,136.9,138.9,141.1,143.5,146.1,149.0,152.2,155.6,159.2
])

# Crear spline cúbico natural
spline = CubicSpline(f, Z, bc_type='natural')

# Primera y segunda derivada
d1 = spline.derivative(1)
d2 = spline.derivative(2)

# Malla fina
x = np.linspace(min(f), max(f), 2000)

# Evaluar primera derivada
y1 = d1(x)

# Graficar primera derivada
plt.figure(figsize=(8,5))

plt.plot(x, y1, label='Primera derivada')

# Línea horizontal en y = 0
plt.axhline(0, color='black', linestyle='--')

plt.xlabel('Frecuencia (Hz)')
plt.ylabel('d|Z|/df')

plt.title('Primera Derivada de la Impedancia')

plt.grid(True)
plt.legend()

plt.show()

# Buscar cambio de signo
f_min = None

for i in range(len(y1)-1):

    if y1[i] < 0 and y1[i+1] > 0:

        f_min = x[i]
        break

# Mostrar frecuencia del mínimo
print(f"Frecuencia del mínimo ≈ {f_min:.4f} Hz")

# Segunda derivada en el mínimo
segunda = d2(f_min)

print(f"Segunda derivada en el mínimo = {segunda:.6f}")