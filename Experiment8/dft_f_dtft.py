import numpy as np
import matplotlib.pyplot as plt
x=eval(input("Enter the sequence"))
x=np.array(x)
N=len(x)
s=np.zeros(N,dtype=complex)
for k in range(N):
  w=2*np.pi*k/N
  for n in range(N):
    s[k]+=x[n]*np.exp(-1j*w*n)

print("The sequence is:",x)
print("The DFT sequence is:",s)
print("Magnitude",np.abs(s))
print("Angle",np.angle(s))
plt.subplot(2,1,1)
plt.stem(np.abs(s))
plt.title("Magnitude")
plt.subplot(2,1,2)
plt.stem(np.angle(s))
plt.title("Angle")
plt.tight_layout()
plt.show()