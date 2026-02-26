import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D


theta = np.linspace(0, 2 * np.pi, 100)
phi = np.linspace(0, np.pi, 100)
theta, phi = np.meshgrid(theta, phi)

# Heart shape formula
x = 16 * np.sin(phi)**3 * np.cos(theta)
y = 16 * np.sin(phi)**3 * np.sin(theta)
z = (13 * np.cos(phi) - 5 * np.cos(2*phi) - 2 * np.cos(3*phi) - np.cos(4*phi))

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Surface with rainbow color
surface = ax.plot_surface(x, y, z, cmap='rainbow', edgecolor='none')
fig.colorbar(surface)

# Set view angle
ax.view_init(elev=30, azim=45)

plt.show()