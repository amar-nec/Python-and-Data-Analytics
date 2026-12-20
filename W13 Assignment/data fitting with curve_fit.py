# Amarnath Pohanerkar
# Date - 12-01-2026
# Basic data fitting with curve_fit.

# Importing required libraries.

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Linear model: y = m*x + b
def linear(x, m, b):
    return m * x + b



# Generate noisy data around a known "true" line
rng = np.random.default_rng(seed=42)   # seed makes results repeatable
true_m, true_b = 2.5, 4.0

x = np.linspace(0, 10, 50)
noise = rng.normal(loc=0.0, scale=2.0, size=x.size)
y = linear(x, true_m, true_b) + noise

# Fit the linear function to the data
popt, pcov = curve_fit(linear, x, y)
m_fit, b_fit = popt
m_err, b_err = np.sqrt(np.diag(pcov))   # 1-sigma parameter uncertainties

print("True parameters:   m = {:.3f}, b = {:.3f}".format(true_m, true_b))
print("Fitted parameters: m = {:.3f} +/- {:.3f}, b = {:.3f} +/- {:.3f}".format(m_fit, m_err, b_fit, b_err))

# Plot original data and fitted line
y_fit = linear(x, *popt)

plt.figure(figsize=(8, 5))
plt.scatter(x, y, color="steelblue", label="Noisy data")
plt.plot(x, y_fit, color="crimson", linewidth=2,label="Fit: y = {:.2f}x + {:.2f}".format(m_fit, b_fit))
plt.xlabel("x")
plt.ylabel("y")
plt.title("Linear Fit Using scipy.optimize.curve_fit")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()


