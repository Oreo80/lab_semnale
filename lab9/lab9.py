import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
import warnings
from joblib import Parallel, delayed


np.random.seed(1504)

N=1000
t = np.linspace(0,1,N)

# 1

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
plt.savefig("ex1.pdf")
plt.show()

# 2

def mse(pred, m=1):
    return np.mean((y[m:] - pred[:-m])**2)

def med_exp(x,alpha):
    s = np.zeros_like(x)
    s[0] = x[0]
    for i in range(1,len(x)):
        s[i] = alpha*x[i] + (1-alpha) * s[i-1]
    return s

def med_exp_dubla(x,alpha,beta,m=1):
    s = np.zeros_like(x)
    b = np.zeros_like(x)

    s[0] = x[0]
    b[0] = x[1]-x[0]

    for i in range(1,len(x)):
        s[i] = alpha*x[i] + (1-alpha)*(s[i-1] + b[i-1])
        b[i] = beta*(s[i] - s[i-1]) + (1-beta)*b[i-1]

    return s + m*b

def med_exp_tripla(x,alpha,beta,gamma,L,m=1):
    s = np.zeros_like(x)
    b = np.zeros_like(x)
    c = np.zeros_like(x)

    s[0] = x[0]
    b[0] = (x[L]-x[0]) / L

    for i in range(1,len(x)):
        if i >= L:
            c_vechi = c[i-L]
        else:
            c_vechi=0
        s[i] = alpha*(x[i] - c_vechi) + (1-alpha)*(s[i-1] + b[i-1])
        b[i] = beta*(s[i] - s[i-1]) + (1-beta)*b[i-1]
        c[i] = gamma*(x[i] - s[i] - b[i-1]) + (1 - gamma)*c_vechi 

    pred = np.zeros_like(x)
    for i in range(len(x)):
        k = i-L+1+(m-1) % L
        if k >=0:
            pred[i]=s[i]+m*b[i] + c[k]
        else:
            pred[i]=s[i]+m*b[i]

    return pred    

alpha = 0.5

# gasirea unui alpha mai aproape de optim
# alpha = a @ b / a @ a

for _ in range(10):
    s = med_exp(y,alpha)
    #  a[t] = x[t] − s[t−1]
    #  b[t] = x[t+1] − s[t−1]

    a = y[1:-1] - s[:-2]
    b = y[2:] - s[:-2]
    alpha = (a @ b) / (a @ a)

print("alpha optimizat:", alpha)



v1 = np.linspace(0,1,100)
mse1 = []
best_mse1 = 1e9
best_a1=0
for a in v1:
    err = mse(med_exp(y,a))
    mse1.append(err)

    if err < best_mse1:
        best_mse1 = err
        best_a1 = a

print("simpla: ", best_mse1, " alpha: ",best_a1)


v2 = np.linspace(0,1,30)
mse2 = []
best_mse2 = 1e9
best_a2=0
best_b2=0
for a in v2:
    min_linie = 1e9
    for b in v2:
        err = mse(med_exp_dubla(y,a,b))
        if err < min_linie:
            min_linie = err

        if err < best_mse2:
            best_mse2 = err
            best_a2 = a
            best_b2 = b
    mse2.append(min_linie)
print("dubla: ", best_mse2, " alpha: ",best_a2, " beta: ",best_b2)


L = round(N/42)
v3 = np.linspace(0,1,15)
mse3 = []
best_mse3 = 1e9
best_a3=0
best_b3=0
best_g3=0
for a in v3:
    min_linie = 1e9
    for b in v3:
        for g in v3:
            err = mse(med_exp_tripla(y,a,b,g,L))
            if err < min_linie:
                min_linie = err

            if err < best_mse3:
                best_mse3 = err
                best_a3 = a
                best_b3 = b
                best_g3 = g
    mse3.append(min_linie)
print("tripla: ", best_mse3, " alpha: ",best_a3, " beta: ",best_b3, " gamma: ", best_g3)

fig, axs = plt.subplots(3, 1, sharex=True)
axs[0].plot(v1, mse1)
axs[0].scatter(best_a1, best_mse1, color="red")
axs[0].set_ylabel("mse simpla")
axs[0].set_yscale("log")
axs[0].grid(True)

axs[1].plot(v2, mse2)
axs[1].scatter(best_a2, best_mse2, color="red")
axs[1].set_ylabel("mse dubla")
axs[1].set_yscale("log")
axs[1].grid(True)

axs[2].plot(v3, mse3)
axs[2].scatter(best_a3, best_mse3, color="red")
axs[2].set_ylabel("mse tripla")
axs[2].set_yscale("log")
axs[2].set_xlabel("alpha")
axs[2].grid(True)

plt.savefig("ex2_mse.pdf")
plt.show()


# # 3

def MA(y,q):
    N = len(y)
    mu=np.zeros(N)
    e=np.zeros(N)

    for i in range(q,N):
        mu[i] = np.mean(y[i-q:i])
        e[i] = y[i]-mu[i]

    E = [e[i-q:i][::-1] for i in range(2*q,N)]
    E = np.array(E)

    theta = np.linalg.lstsq(E, e[2*q : ])[0]

    return mu[2*q:] + E @ theta 

q = 20
pred_ma = MA(y, q)
print("MA q:", q, "mse:", np.mean((y[2 * q :] - pred_ma) ** 2))

fig, axs = plt.subplots(2, 1)
axs[0].plot(t, y, label="serie")
axs[0].plot(t[2 * q :], pred_ma, label="predictie MA")
axs[0].legend()
axs[1].plot(t[-100:], y[-100:], label="serie")
axs[1].plot(t[-100:], pred_ma[-100:], label="predictie MA")
axs[1].set_title("ultimele 100 de puncte")
axs[1].legend()
plt.tight_layout()
plt.savefig("ex3.pdf")
plt.show()


# 4

def eval_arma(p, q_arma):
    warnings.filterwarnings("ignore")
    try:
        model = ARIMA(y, order=(p, 0, q_arma)).fit(method_kwargs={"maxiter": 20})
        pred = model.fittedvalues
        return np.mean((y - pred) ** 2), p, q_arma, pred
    except Exception:
        return 1e9, p, q_arma, None

rezultate = Parallel(n_jobs=-1)(
    delayed(eval_arma)(p, q_arma)
    for p in range(1, 21)
    for q_arma in range(1, 21)
)
best_mse_arma, best_p, best_q, best_pred = min(rezultate, key=lambda x: x[0])

print("ARMA optim: p =", best_p, "q =", best_q, "mse =", best_mse_arma)

fig, axs = plt.subplots(2, 1)
axs[0].plot(t, y, label="serie")
axs[0].plot(t, best_pred, label="ARMA")
axs[0].legend()
axs[1].plot(t[-100:], y[-100:], label="serie")
axs[1].plot(t[-100:], best_pred[-100:], label="ARMA")
axs[1].set_title("ultimele 100 de puncte")
axs[1].legend()
plt.tight_layout()
plt.savefig("ex4.pdf")
plt.show()