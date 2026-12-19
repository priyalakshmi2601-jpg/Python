import numpy as np
import matplotlib.pyplot as plt


frequency = np.linspace(10, 1000, 50)


inductance = np.linspace(0.01, 0.1, 50)


F, L = np.meshgrid(frequency, inductance)


XL = 2 * np.pi * F * L


fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(F, L, XL)


ax.set_xlabel("Frequency (Hz)")
ax.set_ylabel("Inductance (H)")
ax.set_zlabel("Inductive Reactance (Ohms)")
ax.set_title("Frequency, Inductance and Inductive Reactance")

plt.show()
