import numpy as np
import matplotlib.pyplot as plt
x = np.linspace(0, 10, 100)
y = np.sin(x)

fig, ax = plt.subplots (figsize=(10, 6))
ax.plot(x, y, 'b', linewidth=2)
ax.set_xlabel('X values')
ax.set_ylabel('sin(X)')
ax.set_title('Sample Plot for Saving')
ax.grid(True, alpha=0.3)
#S ave the figure
# Common formats: PNG (raster), PDF (vector), SVG (vector), EPS (vector)
fig.savefig('my_plot.png', dpi=300, bbox_inches='tight')
fig.savefig('my_plot.pdf', bbox_inches='tight') # Vector format (scalable)


print("Figure saved as 'my_plot.png' and 'my_plot.pdf'")
print("\nCommon save parameters:")
print(" dpi: Resolution (dots per inch). Higher better quality but larger file")
print("- bbox_inches='tight': Removes extra whitespace")
print("- format: Explicit format specification")
print("- facecolor: Background color")