import numpy as np
import matplotlib.pyplot as plt

n = 20
k = np.arange(n)
x = np.sin(2 * np.pi * 3 * k / n)

d = 15
y = np.roll(x, d)

X = np.fft.fft(x)
Y = np.fft.fft(y)

mul = np.fft.ifft(X * Y).real   # convolutie circulara
div = np.fft.ifft(Y / X).real   # impuls in d

d_mul = np.argmax(np.abs(mul))
d_div = np.argmax(np.abs(div))
print(f"d real = {d}")
print(f"d din inmultire = {d_mul}")
print(f"d din impartire = {d_div}")
# impartirea recupereaza d (teorema deplasarii), inmultirea nu
assert d_div == d

fig, axs = plt.subplots(2, 1, figsize=(10, 6))
axs[0].stem(mul)
axs[0].set_title("IFFT(FFT(x) . FFT(y)) - convolutie circulara")
axs[1].stem(div)
axs[1].set_title(f"IFFT(FFT(y) / FFT(x)) - impuls in d = {d_div}")
plt.tight_layout()
plt.savefig("ex4.pdf")
plt.show()
