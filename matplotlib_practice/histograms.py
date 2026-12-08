import matplotlib.pyplot as plt
import numpy as np


np.random.seed(50)
data = np.random.normal(100, 15, 1000)
fig, (ax1, ax2)= plt.subplots(1, 2, figsize=(10, 5))
# bins = количество или границы интервалов(точность графика)
# edgecolor — цвет рамки/контура
# rwidth — относительная ширина столбика в интервале
hist1 = ax1.hist(data,
                 bins=30,
                 color='skyblue',
                 alpha=0.5,
                 edgecolor='k',
                 rwidth=0.85,
                 label='Normal (100, 15)'
                 )
hist2 = ax2.hist(data,
                 bins=15,
                 color='red',
                 alpha=0.5,
                 edgecolor='k',
                 rwidth=0.85,
                 label='15 bins')
ax1.set(xlabel='Value', ylabel='Frequency', title='Histogram 1st Part')
ax1.grid(True, alpha=0.5, linestyle='-', color='k')
ax1.legend(loc='best')

ax2.set(xlabel='Value', ylabel='Frequency', title='Histogram 2nd Part')
ax2.grid(True, alpha=0.5, linestyle='-', color='k')
ax2.legend(loc='best')
# .tight_layout() — автоподбор отступов между графиками
fig.tight_layout()
plt.show()