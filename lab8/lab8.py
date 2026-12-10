import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1504)

N=1000
t = np.linspace(0,1,N)

# a

coef=np.random.randint(5,15,3)
trend = coef[0]*t**2 + coef[1]*t+ coef[2]

sezon = 3/2*np.sin(2*np.pi*42*t) + np.sin(2*np.pi*67*t)

zgomot = np.random.normal(0,0.6,N)

y = trend + sezon + zgomot

fig, axs = plt.subplots(4, 1, sharex=True)
axs[0].plot(t, y)
axs[0].set_ylabel("serie")
axs[1].plot(t, trend)
axs[1].set_ylabel("trend")
axs[2].plot(t, sezon)
axs[2].set_ylabel("sezon")
axs[3].plot(t, zgomot)
axs[3].set_ylabel("noise")
plt.savefig("ex1a.pdf")
plt.show()


# b

yc = y - np.mean(y)
gamma = [np.sum(yc[i:] * yc[:N-i]) for i in range(N)]
gamma = np.array(gamma)
gamma = gamma / gamma[0]

r = np.correlate(yc, yc, mode='full')[N-1:]
r = r/r[0]

print(np.allclose(gamma,r))

plt.figure()
plt.plot(gamma[:200])
plt.xlabel("lag t")
plt.ylabel("autocorelatie")
plt.savefig("ex1b.pdf")
plt.show()

# c

def AR(y, p, m):
    N = len(y)
    b = y[N-m:]
    l = []
    for i in range(N-m, N):
        l.append(y[i-p:i][::-1])
    Y = np.array(l)
    x = np.linalg.lstsq(Y, b)[0]
    return x, Y @ x

p, m = 20, 500
x, pred = AR(y, p, m)

fig, axs = plt.subplots(2, 1)
axs[0].plot(t, y, label="serie")
axs[0].plot(t[N-m:], pred, label="predictie AR")
axs[0].legend()
axs[1].plot(t[-100:], y[-100:], label="serie")
axs[1].plot(t[-100:], pred[-100:], label="predictie AR")
axs[1].set_title("ultimele 100 de puncte")
axs[1].legend()
plt.tight_layout()
plt.savefig("ex1c.pdf")
plt.show()

# d

test = 200
train = y[:N-test]

def predictie_test(p, m):
    x, _ = AR(train, p, m)
    l = []
    for i in range(N-test, N):
        l.append(y[i-p:i][::-1] @ x)
    return np.array(l)

mse_min = np.inf
for p in range(1, 51):
    for m in range(50, N-test-p+1, 50):
        if m < p:
            continue
        pred = predictie_test(p, m)
        mse = np.mean((pred - y[N-test:])**2)
        if mse < mse_min:
            mse_min = mse
            p_best = p
            m_best = m

print("p =", p_best, "m =", m_best, "MSE =", mse_min)

pred = predictie_test(p_best, m_best)
plt.figure()
plt.plot(t[N-test:], y[N-test:], label="serie")
plt.plot(t[N-test:], pred, label="predictie AR")
plt.legend()
plt.savefig("ex1d.pdf")
plt.show()