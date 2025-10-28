import numpy as np
import matplotlib.pyplot as plt
t=np.linspace(-5,5,100)
n=np.linspace(-5,5,40)
s =int(input("Enter the shifting factor")) #shift 
r=t*(t>=0)
j=n*(n>=0)
plt.subplot(1,2,1)
plt.plot(t-s,r)
plt.xlabel("Time")
plt.ylabel("amplitude")
plt.subplot(1,2,2)
plt.stem(n-s,j)
plt.xlabel("Sample")
plt.ylabel("amplitude")
plt.show()