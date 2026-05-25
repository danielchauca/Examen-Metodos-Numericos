import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import bisect, newton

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

# Crear spline cúbico
spline = CubicSpline(f, Z, bc_type='natural')

# Umbral
Z_th = 150

# Función objetivo
def g(x):
    return spline(x) - Z_th

# METODO DE BISECCION

# Primera raíz
raiz1_bis = bisect(g, 100, 120)

# Segunda raíz
raiz2_bis = bisect(g, 2160, 2530)

print("=== Método de Bisección ===")

print(f"Raíz 1 = {raiz1_bis:.4f} Hz")
print(f"Raíz 2 = {raiz2_bis:.4f} Hz")

# METODO NEWTON-RAPHSON

# Aproximaciones iniciales
raiz1_newton = newton(g, 110)
raiz2_newton = newton(g, 2300)

print("\n=== Método Newton-Raphson ===")

print(f"Raíz 1 = {raiz1_newton:.4f} Hz")
print(f"Raíz 2 = {raiz2_newton:.4f} Hz")

# SENSIBILIDAD

# Derivada del spline
d1 = spline.derivative(1)

# Sensibilidad en raíz cercana a 2000 Hz
sensibilidad = 1 / d1(raiz2_newton)

print("\n=== Sensibilidad ===")

print(f"df/d|Z| ≈ {sensibilidad:.6f}")