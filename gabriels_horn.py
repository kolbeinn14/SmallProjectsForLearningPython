import sympy as sp
import matplotlib.pyplot as plt
import numpy as np

def f(x):
    return 1/x


x = np.linspace(1, 20, 2000)
theta = np.linspace(0, 2*np.pi, 100)

X, T = np.meshgrid(x, theta)

R = f(X) 
Y = R * np.cos(T)
Z = R * np.sin(T)

fig, (ax3d, axtext) = plt.subplots(1, 2, figsize=(10, 5))
ax3d = fig.add_subplot(121, projection='3d')

ax3d.plot_surface(X, Y, Z, cmap="viridis", edgecolor='none')
ax3d.set_xlabel("x")
ax3d.set_ylabel("y")
ax3d.set_zlabel("z")



x = sp.symbols("x")

sol = sp.pi * sp.integrate(1/(x**2), x)
Areal = sol.subs(x, 1) - sol.subs(x, sp.oo)


integrand = (1/(x))*sp.sqrt( 1/(x**4) + 1)
Overflate = 2*sp.pi * sp.integrate(integrand, (x, 1, sp.oo))


axtext.axis('off')
axtext.text(0, 1,
            "Grenser mot uendelig:\n"
            f"Arealen til hornen er {abs(Areal)}\n"
            f"Overflatearealen er {Overflate} ",
            fontsize=12,
            va='top')
plt.show()

