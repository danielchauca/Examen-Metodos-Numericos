import numpy as np
import random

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

# Grado del polinomio
grado = 10

# Ajuste polinómico
coef = np.polyfit(f, Z, grado)

# Evaluar en 1000 Hz
Z_1000 = np.polyval(coef, 1000)

print(f"|Z|(1000 Hz) = {Z_1000:.4f} Ohm")

# VALIDACION LEAVE-ONE-OUT

# Seleccionar 5 puntos aleatorios
indices = random.sample(range(len(f)), 5)

errores = []

for idx in indices:

    # Eliminar un punto
    f_train = np.delete(f, idx)
    Z_train = np.delete(Z, idx)

    # Nuevo ajuste
    coef_loo = np.polyfit(f_train, Z_train, grado)

    # Predicción del punto eliminado
    pred = np.polyval(coef_loo, f[idx])

    # Error relativo
    error = abs((Z[idx] - pred) / Z[idx])

    errores.append(error)

print("\nErrores relativos:")

for e in errores:
    print(f"{e:.6f}")

print("\nError relativo promedio:")
print(f"{np.mean(errores):.6f}")