import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as sig

x = np.genfromtxt("Train.csv", delimiter=',', skip_header=1, usecols=2)
fs = 1 / 3600

#a 3 zile = 72 esantioane
start = 9456
x = x[start:start + 72]

#b
fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(x, 'k', label="brut")
for w in [5, 9, 13, 17]:
    ax.plot(np.convolve(x, np.ones(w), 'valid') / w, label=f"w = {w}")
ax.legend()
plt.savefig("ex6b.pdf")
plt.show()

'''
Exercitiul 6 c)

vreau sa pastrez trendul zilnic (24h) + varfurile de dimineata/seara si sa tai restul
=> taietura la ~10h: tot ce oscileaza mai repede de 10h e zgomot

esantionez din ora in ora => fs = 1/3600 Hz, nyq = fs/2 = 1/7200 Hz
perioada 10h => fc = 1/(10*3600) ~ 2.78e-5 Hz

normalizez la Nyquist
Wn = fc / nyq = 2.78e-5 / 1.39e-4 = 0.2
'''
Wn = 0.2

#d
rp = 5
b_but, a_but = sig.butter(5, Wn, btype='low')
b_che, a_che = sig.cheby1(5, rp, Wn, btype='low')

#e
y_but = sig.filtfilt(b_but, a_but, x)
y_che = sig.filtfilt(b_che, a_che, x)

fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(x, 'k', label="brut")
ax.plot(y_but, label="Butterworth")
ax.plot(y_che, label="Chebyshev rp=5")
ax.legend()
plt.savefig("ex6e.pdf")
plt.show()

n = len(x)
f = fs * np.arange(n // 2) / n
X = [np.abs(np.fft.fft(s) / n)[:n // 2] for s in (x, y_but, y_che)]

fig, ax = plt.subplots(figsize=(12, 6))
ax.stem(f, X[0], linefmt='k', markerfmt='ko', label="brut")
ax.stem(f, X[1], linefmt='C0', markerfmt='C0o', label="Butterworth")
ax.stem(f, X[2], linefmt='C1', markerfmt='C1o', label="Chebyshev rp=5")
ax.set_yscale('log')
ax.legend()
plt.savefig("ex6e_fft.pdf")
plt.show()

'''
Exercitiul 6 e)

aleg Butterworth, e plat in banda de trecere => nu deformeaza amplitudinea traficului
Chebyshev taie mai abrupt dar are ondulatii (rp) care strica nivelul semnalului
'''

#f
fig, axs = plt.subplots(2, 1, figsize=(12, 8))
axs[0].plot(x, 'k', label="brut")
for N in [2, 5, 8]:
    b, a = sig.butter(N, Wn, btype='low')
    axs[0].plot(sig.filtfilt(b, a, x), label=f"Butter N={N}")
axs[0].legend()

axs[1].plot(x, 'k', label="brut")
for rp in [1, 5, 10]:
    b, a = sig.cheby1(5, rp, Wn, btype='low')
    axs[1].plot(sig.filtfilt(b, a, x), label=f"Cheby rp={rp}")
axs[1].legend()
plt.tight_layout()
plt.savefig("ex6f.pdf")
plt.show()

'''
Exercitiul 6 f)

ordin mai mare => taie mai abrupt dar intarzie mai mult si oscileaza
ordin mai mic => netezeste prea putin
rp mai mic la Chebyshev => ondulatii mai mici, se apropie de Butterworth
optim: Butterworth ordin 5, Wn = 0.2
'''

#f fft
fig, axs = plt.subplots(2, 1, figsize=(12, 8))
axs[0].stem(f, X[0], linefmt='k', markerfmt='ko', label="brut")
for i, N in enumerate([2, 5, 8]):
    b, a = sig.butter(N, Wn, btype='low')
    y = sig.filtfilt(b, a, x)
    axs[0].stem(f, np.abs(np.fft.fft(y) / n)[:n // 2], linefmt=f'C{i}', markerfmt=f'C{i}o', label=f"Butter N={N}")

axs[1].stem(f, X[0], linefmt='k', markerfmt='ko', label="brut")
for i, rp in enumerate([1, 5, 10]):
    b, a = sig.cheby1(5, rp, Wn, btype='low')
    y = sig.filtfilt(b, a, x)
    axs[1].stem(f, np.abs(np.fft.fft(y) / n)[:n // 2], linefmt=f'C{i}', markerfmt=f'C{i}o', label=f"Cheby rp={rp}")

axs[0].set_yscale('log')
axs[1].set_yscale('log')
axs[0].legend()
axs[1].legend()
plt.tight_layout()
plt.savefig("ex6f_fft.pdf")
plt.show()
