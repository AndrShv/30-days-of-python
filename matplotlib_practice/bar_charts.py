import matplotlib.pyplot as plt

categories = ['A', 'B', 'C', 'D', 'E']
values = [10, 20, 30, 40, 50]

colors = ['#4e79a7', '#f28e2b', '#e15759', '#76b7b2', '#59a14f']
widths = [0.4, 0.7, 0.9, 0.5, 0.8]  # разная толщина для каждого столбика

fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(
    categories,
    values,
    color=colors,
    width=widths,
    edgecolor='black',
    linewidth=1.2,
    alpha=0.85,
)

ax.set(xlabel='Categories', ylabel='Values', title='Bar Chart Example')
ax.grid(axis='y', linestyle='--', alpha=0.6)

ax.legend(
    bars,
    categories,
    loc='upper center',
    bbox_to_anchor=(0.5, -0.15),
    ncol=len(categories),
)

fig.tight_layout()
plt.show()