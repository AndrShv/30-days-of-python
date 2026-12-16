import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0,10,100)
y1 = np.sin(x)
y2 = np.cos(x)
styles = ["default", "seaborn-v0_8", "ggplot", "dark_background"]

for style in styles:
    plt.style.use(styles[1])
    fig, axes = plt.subplots(figsize=(10, 5))

    axes.plot(x,y1, label="sin x", linewidth=2)
    axes.plot(x,y2, label="cos x", linewidth=2)
    axes.set_title(f"Style: {styles[1]}", fontsize=14)
    axes.legend()
    axes.grid(True, alpha=0.3)



plt.suptitle("Various Styles", fontsize=12, fontweight="bold")
plt.tight_layout()
plt.show()

