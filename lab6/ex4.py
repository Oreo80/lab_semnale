import numpy as np
import matplotlib.pyplot as plt

n = 20
k = np.arange(n)
x = np.sin(2 * np.pi * 3 * k / n)

d = 15
y = np.roll(x, d)

X = np.fft.fft(x)
Y = np.fft.fft(y)

corr = np.fft.ifft(np.conj(X) * Y).real
div = np.fft.ifft(Y / X).real

d_corr = np.argmax(np.abs(corr))
d_div = np.argmax(np.abs(div))
print(f"d real = {d}")
print(f"d din corelatie = {d_corr}")
print(f"d din impartire = {d_div}")

fig, axs = plt.subplots(2, 1, figsize=(10, 6))
axs[0].stem(corr)
axs[0].set_title(f"IFFT(conj(FFT(x)) . FFT(y)), varf in d = {d_corr}")
axs[1].stem(div)
axs[1].set_title(f"IFFT(FFT(y) / FFT(x)) - impuls in d = {d_div}")
plt.tight_layout()
plt.savefig("ex4.pdf")
plt.show()
