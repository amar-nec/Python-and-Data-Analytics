# Amarnath Pohanerkar
# Date - 12-02-2026
# Numerical integration and differentiation.

# Importing required libraries.
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad


# The function to integrate and differentiate: f(x) = sin(x) + 0.5x.
def f(x):
    return np.sin(x) + 0.5 * x


# Analytic derivative of f, used only to check the numerical result.
def exact_derivative(x):
    return np.cos(x) + 0.5



a, b = 0, 5

# Numerical integration with quad
# quad returns (value, estimated absolute error)
integral, error = quad(f, a, b)
exact_integral = 1 - np.cos(5) + 0.25 * 5**2  # antiderivative: -cos(x) + 0.25x^2

print(f"Integral of f(x) = sin(x) + 0.5x over [{a}, {b}]")
print(f"  quad result     : {integral:.10f}")
print(f"  estimated error : {error:.2e}")
print(f"  exact value     : {exact_integral:.10f}")

# Numerical derivative with np.gradient
x = np.linspace(a, b, 200)
y = f(x)
dy_dx = np.gradient(y, x)  # passing x handles the grid spacing

max_err = np.max(np.abs(dy_dx - exact_derivative(x)))
print(f"\nMax difference between np.gradient and exact derivative: {max_err:.2e}")

# Plot
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 7), sharex=True)

ax1.plot(x, y, label="f(x) = sin(x) + 0.5x", color="tab:blue")
ax1.fill_between(x, y, alpha=0.2, color="tab:blue",
                     label=f"Area ≈ {integral:.4f}")
ax1.set_ylabel("f(x)")
ax1.set_title("Function and definite integral over [0, 5]")
ax1.legend()
ax1.grid(True)

ax2.plot(x, dy_dx, label="np.gradient (numerical)", color="tab:red")
ax2.plot(x, exact_derivative(x), "k--", label="Exact: cos(x) + 0.5")
ax2.set_xlabel("x")
ax2.set_ylabel("f'(x)")
ax2.set_title("Numerical derivative")
ax2.legend()
ax2.grid(True)

plt.tight_layout()
plt.savefig("program_13_2_plot.png", dpi=150)
plt.show()


