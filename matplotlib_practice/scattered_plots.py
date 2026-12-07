import matplotlib.pyplot as plt
import numpy as np

np.random.seed(25)
x = np.random.uniform(0, 50, 100)
y = 2*x + np.random.randn(100) * 1.7

fig, ax = plt.subplots(figsize=(10, 5))
ax.scatter(x, y,  alpha = 0.7, color='blue', edgecolor='black', linewidth=2)
ax.set(xlabel='x', ylabel='y', title='Scatter Plot Example')
ax.grid(True, linestyle='--', alpha=0.7)
ax.legend(loc = 'best')
plt.show()