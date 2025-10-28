import numpy as np
import matplotlib.pyplot as plt
def dft(x):
  x=np.array(x, dtype=complex)
  N=len(x)
  X=np.zeros(N,dtype=complex)
  for k in range (N):
    s=0
    for n in range (N):
      a=-2j*np.pi*k*n/N
      s+=x[n]*np.exp(a)
    X[k]=s
  return X
x=eval(input("Enter the input sequence"))
m= eval(input("Enter the shifting factor"))
x=np.array(x)
N=len(x)
k=np.arange(N)
l=-2j*np.pi*m*k/N
X=dft(x)
shift=np.roll(x,m)
X_shift=dft(shift)
g=X*l
print("DFT of Normal x:", X) 
print("DFT of Shifted x:", X_shift) 
print("DFT using Time Shift Property:", g) 
plt.subplot(2, 1, 1) 
plt.stem(X_shift) 
plt.title("DFT of Time-Shifted x") 
plt.subplot(2, 1, 2) 
plt.stem(g) 
plt.title("DFT using Time-Shift Property") 
plt.show()