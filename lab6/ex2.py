import numpy as np
import matplotlib.pyplot as plt

N = 100

x = np.random.rand(N)

fig,axs = plt.subplots(4,1,figsize=(10,6))
axs[0].plot(x)

for i in range(1,4):
    x = np.convolve(x,x)
    axs[i].plot(x)
plt.tight_layout()
plt.savefig("ex2a.pdf")
plt.show()


x = [0] * (N-60) + [1]*10 + [0]*(N-50)
x = np.array(x)

fig,axs = plt.subplots(4,1,figsize=(10,6))
axs[0].plot(x)

for i in range(1,4):
    x = np.convolve(x,x)
    axs[i].plot(x)
plt.tight_layout()
plt.savefig("ex2b.pdf")
plt.show()