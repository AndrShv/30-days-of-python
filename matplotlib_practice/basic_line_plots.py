import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100) # Создаём массив из 100 точек от 0 до 10
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.sin(x) * np.cos(x)

plt.style.use('default')
fig, ax = plt.subplots(figsize=(10,5)) # Создаём фигуру размером 10x5 дюймов
ax.set(xlabel='x', ylabel='y', title='Sine Wave')

ax.grid(True, linestyle='--', alpha=0.7)

ax.plot(x, y1, label='sin(x)', color='blue', linestyle='-', linewidth=2)
ax.plot(x, y2, label='cos(x)', color='red', linestyle='-', linewidth=2)
ax.plot(x, y3, label='sin(x) * cos(x)', color='green', linestyle='-', linewidth=2)

plt.legend(loc = 'best') # Добавляем легенду в график

plt.show()