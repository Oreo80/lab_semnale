import numpy as np
import matplotlib.pyplot as plt


def dreptunghiulara(N):
    return np.ones(N)


def hanning(N):
    n = np.arange(N)
    return 0.5 * (1 - np.cos(2 * np.pi * n / N))


Nw = 200
t = np.linspace(0, 0.1, Nw)
x = np.sin(2 * np.pi * 100 * t)

fig, axs = plt.subplots(3, 1, figsize=(10, 6))
axs[0].plot(x)
axs[0].set_title("originala")
axs[1].plot(x * dreptunghiulara(Nw))
axs[1].set_title("dreptunghiulara")
axs[2].plot(x * hanning(Nw))
axs[2].set_title("Hanning")
plt.tight_layout()
plt.savefig("ex5.pdf")
plt.show()
