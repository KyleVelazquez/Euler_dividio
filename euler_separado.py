import math

# Función de la ecuación diferencial dy/dt = y
def f(t, y):
    return y

# Parámetros
t0 = 0
y0 = 1
h = 0.2
tf = 1

n = int((tf - t0) / h)

# Listas
t_values = [t0]
y_euler = [y0]
y_exact = [math.exp(t0)]

t = t0
y = y0

# Método de Euler
for i in range(n):
    y = y + h * f(t, y)
    t = t + h
    
    t_values.append(t)
    y_euler.append(y)
    y_exact.append(math.exp(t))

# Resultados
print("t\tEuler\t\tExacta")
for i in range(len(t_values)):
    print(f"{t_values[i]:.1f}\t{y_euler[i]:.6f}\t{y_exact[i]:.6f}")