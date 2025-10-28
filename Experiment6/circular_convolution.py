import numpy as np 
def circular_convolution(x,h): 
    N=max(len(x),len(h)) 
    if len(x)<N: 
        x=x+[0]*(N-len(x)) 
    if len(h)<N: 
        h=h+[0]*(N-len(h)) 
    y=np.zeros(N,dtype=complex) 
    for n in range(N): 
        for k in range(N): 
            y[n]+=x[k]*h[(n-k)%N] 
    return y 
#Defining Samples 
x1=np.array([1,2,3,4]) 
x2=np.array([5,6,7,8]) 
print("x1(n)=",x1) 
print("x2(n)=",x2) 
print() 

X1=np.fft.fft(x1) 
X2=np.fft.fft(x2) 
N=len(x1) 
#circular convolution 
circular_conv=circular_convolution(x1,x2) 
print("Circular Convolution:") 
print("Circular Convolution of x1 and x2:", circular_conv) 
print("IDFT(DFT(x1)*(DFT(x2)):",np.fft.ifft(X1*X2)) 
if np.allclose(circular_conv,np.fft.ifft(X1*X2)): 
    print("Circular Convolution property is verified.") 
else: 
    print("Circular Convolution property is not verified.") 