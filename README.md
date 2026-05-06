# Método de Euler - Ecuación Diferencial Separable

## Problema

Se resuelve la ecuación diferencial:

dy/dt = y, con condición inicial y(0) = 1

## Solución analítica

Separando variables:

dy/y = dt

Integrando:

ln(y) = t + C

Despejando:

y(t) = Ce^t

Con la condición inicial:

y(0) = 1 → C = 1

Solución exacta:

y(t) = e^t

## Método de Euler

Se utilizó el método de Euler con:

- Intervalo: [0,1]
- Paso: h = 0.2

Fórmula:

y(n+1) = y(n) + h*f(t, y)

## Resultados

Se comparan los valores aproximados con la solución exacta.

Se observa que el método de Euler introduce error que aumenta conforme crece t.

## Autor

Tu nombre aquí