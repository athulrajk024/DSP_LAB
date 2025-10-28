import matplotlib.pyplot as plt
import numpy as np
t=np.linspace(-5,5,500)
m=np.arange(-10,11)
s=t*(t>=0)
k=m*(m>=0)
plt.subplot(2,1,1)
plt.plot(-t,s)
plt.subplot(2,1,2)
plt.stem(-m,k)
plt.show()



