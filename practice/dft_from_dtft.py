import numpy as np
import matplotlib.pyplot as plt
x=eval(input("Enter the sequence"))
x=np.array(x)
N=len(x)
y=np.zeros(N)
for n in range(N):
  s=0
  w=2j*np.pi*k/N
  for k in range(N):
    s+=x[n]*np.exp(-1j*w*n)
  y[k]=s
