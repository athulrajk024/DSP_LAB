import numpy as np
import matplotlib.pyplot as plt

def auto_correlate(x):
  N=len(x)
  len_y=2*N-1
  auto=np.zeros(len_y)
  lag=np.arange(-(N-1),N)

  for i in range(len_y):
    m=lag[i]
    s=0
    start=max(0,m)
    stop=min((N-1),N-1+m)
    for n in range(start,stop+1):
      s+=x[n]*x[n-m]
    auto[i]=s
  return auto
x=eval(input("Enter the sequence"))
x=np.array(x)
autoco=auto_correlate(x)
print(autoco)
plt.stem(autoco)
plt.show()