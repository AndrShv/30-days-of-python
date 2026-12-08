import matplotlib.pyplot as plt
import numpy as np

np.random.seed(50)
data1 = np.random.normal(100, 15, 1000)
data2 = np.random.normal(120, 15, 1000)
x = np.linspace(0, 10, 100)

fig, axes = plt.subplots(2, 2, figsize=(10, 5))
# Массив 2*2
fig.suptitle('Histogram', fontsize=20, fontweight='bold')

line1 = axes[0, 0].plot(
    x,
    np.sin(x),
    color='blue',
    linewidth=1.2,
    alpha=0.5,
    label='sin(x)',
)
axes[0, 0].set(xlabel='x', ylabel='y', title='Line Sin(x)')
axes[0, 0].grid(True, linestyle='--', axis='y', alpha=0.5, color='black')
axes[0, 0].legend(loc='best')

hist1 = axes[0, 1].hist(
    data1,
    bins=50,
    color='red',
    linewidth=1.2,
    alpha=0.5,
    edgecolor='black',
    rwidth=0.85,
    label='data1',
)
axes[0, 1].set(xlabel='x', ylabel='y', title='Hist1 of Dataset 1')
axes[0, 1].grid(True, linestyle='--', axis='y', alpha=0.5, color='black')
axes[0, 1].legend(loc='best')

bar2 = axes[1, 0].bar(
    x,
    np.cos(x),
    color='green',
    linewidth=1.2,
    alpha=0.5,
    edgecolor='black',
    width=0.25,
    label='cos(x)',
)
axes[1, 0].set(xlabel='x', ylabel='y', title='Bar2 of Cos(x)')
axes[1, 0].grid(True, linestyle='--', axis='y', alpha=0.5, color='black')
axes[1, 0].legend(loc='best')

hist2 = axes[1, 1].hist(
    data2,
    bins=50,
    color='red',
    linewidth=1.2,
    alpha=0.5,
    edgecolor='black',
    rwidth=0.85,
    label='data2',
)
axes[1, 1].set(xlabel='x', ylabel='y', title='Hist2 of Dataset 2')
axes[1, 1].grid(True, linestyle='--', axis='y', alpha=0.5, color='black')
axes[1, 1].legend(loc='best')

fig.tight_layout()
plt.show()