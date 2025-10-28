import numpy as np 
import matplotlib.pyplot as plt 
def dft(x): 
    N = len(x) 
    X = np.zeros(N, dtype=complex) 
    for k in range(N):  # for each frequency index 
        for n in range(N):  # sum over all time samples 
            X[k] += x[n] * np.exp(-2j * np.pi * k * n / N) 
    return X 
def idft(X): 
    N = len(X) 
    x = np.zeros(N, dtype=complex) 
    for n in range(N):  # for each time index 
        for k in range(N):  # sum over all frequency components 
            x[n] += X[k] * np.exp(2j * np.pi * k * n / N) 
    return x / N 
28 
 
x = np.array(list(map(int, input("Enter x(n): ").split()))) 
h = np.array(list(map(int, input("Enter h(n): ").split()))) 
L = len(x) 
M = len(h) 
N = L + M - 1   
x = np.concatenate((x, np.zeros(N - L))) 
h = np.concatenate((h, np.zeros(N - M))) 
X = dft(x) 
H = dft(h) 
Y = X * H 
y = idft(Y) 
y = np.real(y) 
print("Linear Convolution:",y) 
plt.stem(y) 
plt.title("linear convolution using circular convolution") 
plt.xlabel("n") 
plt.ylabel("y(n)") 
plt.show()