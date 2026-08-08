import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 5, 100)
y = np.exp(x)

plt.plot(x, y)
plt.title("Exponential Growth")
plt.show()