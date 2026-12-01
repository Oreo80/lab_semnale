import numpy as np
import matplotlib.pyplot as plt

B = 1
t = np.linspace(-3,3,10000)
x = np.sinc(t * B)**2

Fs= np.array([1,1.5,2,4])
fig, axs = plt.subplots(2, 2, figsize=(10, 6))
axs = axs.flat
for i in range(4):
    Ts = 1/Fs[i]
    n = np.arange(np.ceil(-3/Ts), np.floor(3/Ts) + 1)
    tn = n * Ts
    xn = np.sinc(B * tn) ** 2

    xxt = np.zeros_like(t)
    for k in range(len(tn)):
        xxt += xn[k] * np.sinc((t - tn[k]) / Ts)

    axs[i].plot(t,x,'black')
    axs[i].plot(t,xxt, 'r--')
    axs[i].stem(tn,xn, basefmt='k')
    axs[i].grid(color='#ebebeb')
    axs[i].set_title(f"Fs = {Fs[i]}")

plt.savefig("ex1.pdf")
plt.show()

