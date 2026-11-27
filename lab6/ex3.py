import numpy as np
import matplotlib.pyplot as plt

N = 100
p = np.random.randint(1,20,N+1)
q = np.random.randint(1,20,N+1)

r_conv = np.convolve(p,q)

L = len(p) + len(q) - 1
p_fft = np.fft.fft(p,L)
q_fft = np.fft.fft(q,L)

r_fft = np.fft.ifft(p_fft * q_fft).real

# print(r_conv)
# print(r_fft)

print(np.allclose(r_conv,r_fft))