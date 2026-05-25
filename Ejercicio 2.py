import numpy as np
from scipy.interpolate import CubicSpline
from scipy.interpolate import lagrange

# =========================================
# DATOS DEL PROBLEMA
# =========================================

# Frecuencia (kHz)
f = np.array([
10.0,12.5,15.0,17.5,20.0,22.5,25.0,27.5,30.0,32.5,
35.0,37.5,40.0,42.5,45.0,47.5,50.0,52.5,55.0,57.5,
60.0,62.5,65.0,67.5,70.0,72.5,75.0,77.5,80.0,82.5,
85.0,87.5,90.0,92.5,95.0,97.5,100.0,102.5,105.0,107.5
])

# Voltaje V(f)
V = np.array([
0.842,0.911,0.986,1.062,1.143,1.227,1.314,1.401,1.482,1.551,
1.216,1.048,0.866,0.689,0.521,0.364,0.223,0.103,0.012,-0.041,
-0.057,-0.034,0.018,0.096,0.197,0.318,0.452,0.579,0.700,0.809,
0.611,0.688,0.756,0.811,0.856,0.894,0.926,0.954,0.980,1.004
])

# Impedancia |Z|
Z = np.array([
182.4,178.9,175.1,171.0,166.8,162.7,158.9,155.4,152.0,149.0,
146.1,145.2,145.8,147.3,149.9,153.5,158.0,163.2,168.9,174.8,
180.5,186.2,191.5,196.2,200.1,203.1,205.2,206.3,206.1,204.7,
198.0,194.4,190.9,187.8,185.1,183.0,181.6,180.8,180.6,180.9
])

# =========================================
# PARTE 1
# INTERPOLACIÓN DE LAGRANGE
# =========================================

# 41 kHz
f1 = np.array([37.5,40.0,42.5])

V1 = np.array([1.048,0.866,0.689])
P_V41 = lagrange(f1, V1)
V_41 = P_V41(41.0)

Z1 = np.array([145.2,145.8,147.3])
P_Z41 = lagrange(f1, Z1)
Z_41 = P_Z41(41.0)

# 73 kHz
f2 = np.array([70.0,72.5,75.0])

V2 = np.array([0.197,0.318,0.452])
P_V73 = lagrange(f2, V2)
V_73 = P_V73(73.0)

Z2 = np.array([200.1,203.1,205.2])
P_Z73 = lagrange(f2, Z2)
Z_73 = P_Z73(73.0)

print("===== INTERPOLACIÓN DE LAGRANGE =====")
print("V(41 kHz) =", V_41)
print("|Z|(41 kHz) =", Z_41)

print("V(73 kHz) =", V_73)
print("|Z|(73 kHz) =", Z_73)

# =========================================
# SPLINE CÚBICO NATURAL
# =========================================

spline_V = CubicSpline(f, V, bc_type='natural')
spline_Z = CubicSpline(f, Z, bc_type='natural')

print("\n===== SPLINE CÚBICO =====")

print("Spline V(41) =", spline_V(41.0))
print("Spline Z(41) =", spline_Z(41.0))

print("Spline V(73) =", spline_V(73.0))
print("Spline Z(73) =", spline_Z(73.0))

# =========================================
# PARTE 2
# DERIVACIÓN NUMÉRICA
# =========================================

h = 2.5

# =========================================
# DIFERENCIA CENTRADA ORDEN 2
# =========================================

dV40_o2 = (0.689 - 1.048)/(2*h)
dV70_o2 = (0.318 - 0.096)/(2*h)
dV100_o2 = (0.954 - 0.894)/(2*h)

print("\n===== ORDEN 2 =====")

print("dV/df en 40 kHz =", dV40_o2)
print("dV/df en 70 kHz =", dV70_o2)
print("dV/df en 100 kHz =", dV100_o2)

# =========================================
# DIFERENCIA CENTRADA ORDEN 4
# =========================================

dV40_o4 = (-0.521 + 8*0.689 - 8*1.048 + 1.216)/(12*h)

dV70_o4 = (-0.579 + 8*0.318 - 8*0.096 + 0.018)/(12*h)

dV100_o4 = (-1.004 + 8*0.954 - 8*0.894 + 0.856)/(12*h)

print("\n===== ORDEN 4 =====")

print("dV/df en 40 kHz =", dV40_o4)
print("dV/df en 70 kHz =", dV70_o4)
print("dV/df en 100 kHz =", dV100_o4)

# =========================================
# PROGRESIVA ORDEN 2
# =========================================

dV10_prog = (-3*0.842 + 4*0.911 - 0.986)/(2*h)

print("\n===== PROGRESIVA ORDEN 2 =====")

print("dV/df en 10 kHz =", dV10_prog)

# =========================================
# DERIVADA DEL SPLINE
# =========================================

dspline_V = spline_V.derivative()

print("\n===== DERIVADA DEL SPLINE =====")

print("dV/df en 40 kHz =", dspline_V(40.0))
print("dV/df en 70 kHz =", dspline_V(70.0))
print("dV/df en 100 kHz =", dspline_V(100.0))
print("dV/df en 10 kHz =", dspline_V(10.0))
# =========================================
# PARTE 3
# MÉTODO DE BISECCIÓN
# =========================================

print("\n===== MÉTODO DE BISECCIÓN =====")

# -----------------------------------------
# PRIMERA RAÍZ
# Intervalo: [55, 57.5]
# -----------------------------------------

a = 55.0
b = 57.5

for i in range(20):

    c = (a + b)/2

    Va = spline_V(a)
    Vc = spline_V(c)

    if Va * Vc < 0:
        b = c
    else:
        a = c

raiz1 = (a + b)/2

print("Primera raíz =", raiz1)

# -----------------------------------------
# SEGUNDA RAÍZ
# Intervalo: [62.5, 65]
# -----------------------------------------

a = 62.5
b = 65.0

for i in range(20):

    c = (a + b)/2

    Va = spline_V(a)
    Vc = spline_V(c)

    if Va * Vc < 0:
        b = c
    else:
        a = c

raiz2 = (a + b)/2

print("Segunda raíz =", raiz2)