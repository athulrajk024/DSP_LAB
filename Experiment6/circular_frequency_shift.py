import numpy as np
import matplotlib.pyplot as plt

def dft(x):
    x = np.array(x, dtype=complex)
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        s = 0
        for n in range(N):
            a = -2j * np.pi * k * n / N
            s += x[n] * np.exp(a)
        X[k] = s
    return X
x=eval(input("Enter the sequence"))
m=eval(input("Enter the circular shift"))
x=np.array(x)

N=len(x)
n=np.arange(N)
x_modulated=x*np.exp(1j*2*np.pi*m*n/N)
X=dft(x)
X_modulated=dft(x_modulated)
x_shifted=np.roll(X,m)

plt.subplot(2,2,1)
plt.stem(n,np.abs(X))
plt.title("Original DFT |X[k]|") 
plt.subplot(2, 2, 2) 
plt.stem(n, np.real(X_modulated)) 
plt.title("DFT of Modulated Sequence |X_mod[k]|") 
plt.subplot(2, 2, 3) 
plt.stem(n, np.real(x_shifted)) 
plt.title("Circularly Shifted DFT Re{X[(k-m)N]}") 
plt.tight_layout() 
plt.show()