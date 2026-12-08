import numpy as np
import matplotlib.pyplot as plt

categories = ["Category 1", "Category 2", "Category 3"]
product_a = [13, 35, 21]
product_b = [20, 25, 30]
product_c = [35, 20, 25]
colors = ["blue", "red", "green"]
x = np.arange(len(categories))
width = 0.25
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(10, 5))
bar1 = plt.bar(
    x - width,
    product_a,
    label="Product A",
    width=width,
    color=colors[0],
    linewidth=1.2,
    edgecolor='black',
    alpha=0.85,
)
bar2 = plt.bar(
    x,
    product_b,
    label="Product B",
    width=width,
    color=colors[1],
    linewidth=1.2,
    edgecolor='black',
    alpha=0.85,
)
bar3 = plt.bar(
    x+width,
    product_c,
    label="Product C",
    width=width,
    color=colors[2],
    linewidth=1.2,
    edgecolor='black',
    alpha=0.85,
)

ax1.set(xlabel='x', ylabel='y', title='Bar1 Bar Chart Example')
ax1.grid(True, alpha=0.5, linestyle='--', color='k')

ax2.set(xlabel='x', ylabel='y', title='Bar2 Bar Chart Example')
ax2.grid(True, alpha=0.5, linestyle='--', color='k')

ax3.set(xlabel='x', ylabel='y', title='Bar3 Bar Chart Example')
ax3.grid(True, alpha=0.5, linestyle='--', color='k')


plt.xlabel("Categories")
plt.ylabel("Values")
plt.title("Grouped Bar Chart")
plt.legend()
plt.show()
