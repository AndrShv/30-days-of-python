import matplotlib.pyplot as plt
import numpy as np
import pandas as pd




# Основные понятия:
# 1) Figure (фигура) - Контейнер верхнего уровня (всё окно или вся страница целиком)
# 2) Axes (координатные оси/области построения) - Непосредственно область построения графика (где отображаются данные)
# 3) Axis (ось) - Объекты, представляющие числовые шкалы (ось x, ось y)
# Представьте Figure как холст, а Axes — как отдельные картины, размещённые на этом холсте


plt.style.use('default')  # Используем стиль по умолчанию для графиков
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y)
plt.plot(y, x)
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.title('Simple Line Plot')
plt.show()