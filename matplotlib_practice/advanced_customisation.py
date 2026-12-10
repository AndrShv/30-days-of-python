import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

fig, ax = plt.subplots(1, 2, figsize=(12, 5))

ax[0].plot(
    x,
    y1,
    linestyle="--",
    label="sin(x)",
    color="red",
    linewidth=2,
    alpha=0.6,
)

ax[1].plot(
    x,
    y2,
    linestyle="-.",
    color="green",
    linewidth=2,
    alpha=0.6,
)

max_idx_sin = np.argmax(y1)
max_idx_cos = np.argmin(y2)

ax[0].annotate(
    text="Sin Maximum",
    xy=(x[max_idx_sin], y1[max_idx_sin]),  # координты кончика стрелки
    xytext=(x[max_idx_sin] + 1, y1[max_idx_sin] + 0.3),
    arrowprops=dict(
        arrowstyle="->",
        color="blue",
        linewidth=2
    ),
    fontsize=10,
    color="orange",
    fontweight="bold",
)
ax[1].annotate(
    text="Cos Minimum",
    xy=(x[max_idx_cos], y2[max_idx_cos]),
    xytext=(x[max_idx_cos] + 1, y2[max_idx_cos] + 0.3),
    arrowprops=dict(
        arrowstyle="->",
        color="yellow",
        linewidth=2
    ),
    fontsize=10,
    color="indigo",
    fontweight="bold"
)


ax[0].text(
    x=0.04,
    y=0.92,
    s="This is a Sin wave",
    transform=ax[0].transAxes,
    fontsize=10,
    verticalalignment="top",
    bbox=dict(
        boxstyle="round",
        edgecolor="black",
        facecolor="wheat",
        alpha=0.6,
    ),
)

ax[1].text(
    x=0.04,
    y=0.92,
    s="This is a Cos wave",
    transform=ax[1].transAxes,
    fontsize=10,
    verticalalignment="top",
    bbox=dict(
        boxstyle="round",
        edgecolor="black",
        facecolor="wheat",
        alpha=0.6,
    ),

)

ax[0].set(
    xlabel="X values",
    ylabel="Y values",
    xticks=np.arange(0, 11, 1),
    yticks=np.arange(-1.0, 1.25, 0.5),
)
ax[0].set_title("Annotated Sin Plot", fontsize=14, fontweight="bold", color="pink")
ax[0].legend(loc="best",
             frameon=True,
             fancybox=True,
             shadow=True,
             fontsize=10,
             title="Sin Plot"
             )
ax[0].grid(True, alpha=0.3)

ax[1].set_title("Annotated Cos p")
ax[1].legend(loc="best",
             frameon=True,
             fancybox=True,
             shadow=True,
             fontsize=10,
             title="Cos Plot"
             )
ax[1].grid(True, alpha=0.3)

fig.tight_layout()
plt.show()




