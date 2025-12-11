import numpy as np
import sympy as sp


e = np.e
x, y = sp.symbols("x y")

eq1 = x**2 + y**2 - 25
eq2 = e**x + y - 10
initial_guess:tuple = (-2, 5)

sol = sp.nsolve((eq1, eq2), (x, y), initial_guess)
print(sol)
