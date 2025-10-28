import numpy as np
import matplotlib.pyplot as plt
def linear_conv_m(x,h):
  len_x=len(x)
  len_h=len(h)
  len_y=len_x+len_h-1
  y=np.zeros(( len_y , len_x ))
  for i in range(len_y):
    for j in range(len_x):
      if 0<=i-j<len_h:
        y[i][j]=h[i-j]
  z=y@x
  return z
x=eval(input("Enter the sequence"))
h=eval(input("Enter the sequence"))
result=linear_conv_m(x,h)
print("The result is",result)
