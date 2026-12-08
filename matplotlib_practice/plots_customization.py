import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
plt.style.use('default')

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(x, x, label='Solid Line', color='blue', linestyle='-', linewidth=2)
ax.plot(x, x + 1, label='Dashed Line', color='red', linestyle='--', linewidth=2)
ax.plot(x, x + 2, label='Dash-Dot Line', color='green', linestyle='-.', linewidth=2)
ax.plot(x, x + 3, label='Dotted Line', color='magenta', linestyle=':', linewidth=2)
ax.plot(x, x + 4, label='Circles', color='cyan', linestyle='-', marker='o', markevery=10, linewidth=2)
ax.plot(x, x + 5, label='Squares', color='gold', linestyle='-', marker='s', markevery=10, linewidth=2)
ax.plot(x, x + 6, label='Triangles', color='orange', linestyle='-', marker='^', markevery=10, linewidth=2)

ax.set(xlabel='x', ylabel='y', title='Line Styles and Markers')
ax.grid(True, linestyle='--', alpha=0.7)
ax.legend(loc='best')
plt.show()