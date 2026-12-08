import matplotlib.pyplot as plt

categories = ['A', 'B', 'C', 'D', 'E']
values = [10, 20, 30, 40, 50]

colors = ['#4e79a7', '#f28e2b', '#e15759', '#76b7b2', '#59a14f']
widths = [0.4, 0.7, 0.9, 0.5, 0.8]
if len(categories) != len(values):
    raise ValueError("The length of categories and values must be the same.")
if len(widths) != len(colors):
    raise ValueError("The length of widths and colors must be the same.")


# nrows = количество строк, ncols = количество столбцов
fig, (ax1, ax2) = plt.subplots(1,3, figsize=(10, 5))
bar1 = ax1.bar(
    categories,
    values,
    color=colors,
    width=widths,
    edgecolor='black',
    linewidth=1.2,
    alpha=0.85,
)

bar2 = ax2.barh(
    categories,
    values,
    color=colors,
    height=widths,
    edgecolor='black',
    linewidth=1.2,
    alpha=0.85,
)

ax1.set(xlabel='Categories', ylabel='Values', title='Vertical Bar Chart Example')
ax1.grid(axis='y', linestyle='--', alpha=0.6)

ax1.legend(
    bar1,
    ['Vertical Bars'],
    loc='upper center',
    bbox_to_anchor=(0.5, -0.15),
    ncol=1,
)


ax2.set(xlabel='Values', ylabel='Categories', title='Horizontal Bar Chart Example')
ax2.grid(axis='x', linestyle='--', alpha=0.6)

ax2.legend(
    bar2,
    ['Horizontal Bars'],
    loc='upper center',
    bbox_to_anchor=(0.5, -0.15),
    ncol=1,
)
fig.tight_layout()
plt.show()