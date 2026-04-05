import numpy as np
import matplotlib.pyplot as plt  # librería para graficar

# Crear la matriz y resolver el sistema para calcular a, b y c
# Tenemos los puntos (1,1), (2,2) y (3,0) por tanto, armamos el sistemita reemplazando con ellos...
# Matriz del sistema: 
# a*1^2 + b*1 + c = 1
# a*2^2 + b*2 + c = 2
# a*3^2 + b*3 + c = 0
A = np.array([
    [1**2, 1, 1],
    [2**2, 2, 1],
    [3**2, 3, 1]
])
# y ahora los términos libres (los valores a la derecha de | )
y = np.array([1, 2, 0])

# Resolver para [a, b, c]
coef = np.linalg.solve(A, y)
a, b, c = coef

# Puntos conocidos
xx = np.array([1, 2, 3])
yy = np.array([1, 2, 0])

# Generar 100 puntos equiespaciados entre 0 y 4
x = np.linspace(0, 4, 100)

# Función de la parábola
f = lambda t: a * t**2 + b * t + c

# Graficar
plt.plot(xx, yy, '*')  # puntos
plt.plot(x, f(x))      # parábola
plt.show()