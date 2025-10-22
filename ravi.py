import numpy as np
import matplotlib.pyplot as plt
from scipy.constants import pi

x = np.linspace(0, 2 * pi, 100)  # 0 to 2π
y = np.sin(x)  # sine wave

plt.plot(x, y)
plt.title("Sine Wave")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.show()
