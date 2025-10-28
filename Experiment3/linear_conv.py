import numpy as np 
import matplotlib.pyplot as plt 
def linear_convolution(x, h): 
    len_x = len(x) 
    len_h = len(h) 
    len_y = len_x + len_h - 1 
    y = np.zeros(len_y) 
    for n in range(len_y): 
        s = 0 
        for k in range(len_x): 
            if 0 <= n - k < len_h: 
                s += x[k] * h[n - k] 
        y[n] = s  
    return y 
x = eval(input("Enter x (list of elements): ")) 
h = eval(input("Enter h (list of elements): ")) 
result = linear_convolution(x, h) 
plt.stem(np.arange(len(result)), result) 
plt.xlabel("n") 
plt.ylabel("y[n]") 
plt.title("Linear Convolution") 
plt.grid(True) 
plt.show() 
print("y(n) =", result) 