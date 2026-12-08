import matplotlib.pyplot as plt
import numpy as np


np.random.seed(50)
data1 = np.random.normal(100,15, 1000)
data2 = np.random.normal(120, 15,1000)
fig, ax = plt.subplots(figsize = (10, 5))
hist1 = ax.hist(data1,
                 color = 'blue',
                 label = 'Dataset 1',
                 alpha = 0.5,
                 rwidth = 0.8,
                 edgecolor = 'black',
                 bins = 50)

hist2 = ax.hist(data2,
                 alpha = 0.8,
                 label = 'Dataset 2',
                 color = 'red',
                 rwidth = 0.8,
                 edgecolor = 'black',
                 bins = 50)

ax.set(xlabel='Categories', ylabel='Values', title='Hist Chart')
ax.grid(True, linestyle='--', axis='y', alpha=0.5, color='black')
ax.legend(loc="best")


fig.tight_layout()
plt.show()

