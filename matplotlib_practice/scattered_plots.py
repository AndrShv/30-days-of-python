import matplotlib.pyplot as plt
import numpy as np

np.random.seed(25)
x1= np.random.uniform(0, 50, 100)
y2 = 2*x1 + np.random.randn(100) * 1.7

fig1, ax = plt.subplots(figsize=(10, 5))
ax.scatter(x1, y2,  alpha = 0.7, color='blue', edgecolor='black', linewidth=2)
ax.set(xlabel='x1', ylabel='y2', title='Scatter Plot Example 1 with Random Data')
ax.grid(True, linestyle='--', alpha=0.7)
ax.legend(['Data Points'], loc='upper left')
plt.show()


np.random.seed(25)
x2 = np.random.randn(100)
y2 = np.random.randn(100)
colors = np.random.rand(100)
sizes = 1000 * np.random.rand(100)

fig2, ax = plt.subplots(figsize=(10, 5))
ax.scatter(x2, y2, c=colors, edgecolor='black', linewidth=2, s=sizes, alpha = 0.7, cmap='plasma')
ax.set(xlabel='x2', ylabel='y2', title='Scatter Plot Example 2 with Random Data, Colors and Sizes')
ax.grid(True, linestyle='--', alpha=0.7)
ax.legend(['Data Points'], loc='upper left')
plt.show()