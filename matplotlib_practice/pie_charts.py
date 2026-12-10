import matplotlib.pyplot as plt

categories = ["North", "South", "East", "West"]
sizes = [35, 25, 10, 30]
colors = ["red", "green", "blue", "cyan"]
explode = (0.2, 0, 0, 0)

fig, ax = plt.subplots(figsize=(10, 5))
total = sum(sizes)
ax.pie(
    sizes,
    explode=explode,
    labels=categories,
    colors=colors,
    autopct=lambda p: f"{p:.1f}%\n({p * total / 100:.0f})",
    # pctdistance — радиус (0 = центр круга, 1 = край), на котором ставятся подписи процентов/значений (autopct)
    pctdistance=0.78,
    # labeldistance — радиус (1.0 = край круга), на котором ставятся подписи категорий
    labeldistance=1.08,
    # startangle — начальный угол поворота первого сектора в градусах (90 = вверх, на 12 часов)
    startangle=90,
    # counterclock — направление построения секторов (False = по часовой стрелке, True = против)
    counterclock=False,
    shadow=True,
    # wedgeprops — словарь настроек для самих секторов
    wedgeprops=dict(
        width=0.42,  # width — толщина кольца (если меньше 1.0, например 0.4, получится donut chart)
        linewidth=2,
    ),
    textprops=dict(fontsize=11),
)
ax.set_title("Sales Distribution by Region", fontsize=14, fontweight="bold")
plt.show()