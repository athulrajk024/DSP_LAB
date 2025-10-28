import numpy as np
import matplotlib.pyplot as plt
def dft(x):
  x=np.array(x,dtype=complex)
  N=len(x)
  X=np.zeros(N,dtype= complex)
  for k in range (N):
    s=0
    for n in range(N-1):
      a=-2j*np.pi*k*n/N
      s+=x[n]*np.exp(a)
    X[k]=s
  return X
x=eval(input("Enter the Sequence"))
X=dft(x)
print("result",X)
plt.subplot(2,1,1)
plt.stem(np.abs(X))
plt.xlabel("k")
plt.ylabel("X[k]")
plt.title("Magnitude spectrum")
plt.grid()
plt.subplot(2,1,2)
plt.stem(np.angle(X))
plt.xlabel("k")
plt.ylabel("<X[k]")
plt.title("Angle")
plt.grid()
plt.show()




