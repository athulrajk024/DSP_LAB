import numpy as np
import matplotlib.pyplot as plt

def dft(x):
    x = np.array(x, dtype=complex)
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        s = 0
        for n in range(N):
            a = -2j * np.pi * k * n / N
            s += x[n] * np.exp(a)
        X[k] = s
    return X

# Input sequences
x = eval(input("Enter the first sequence: "))
y = eval(input("Enter the second sequence: "))

x = np.array(x, dtype=complex)
y = np.array(y, dtype=complex)

# Time-domain multiplication
m = np.multiply(x, y)

# Frequency-domain convolution (Multiplication Property)
X = dft(x)
Y = dft(y)
N = len(x)
G = (1 / N) * np.convolve(X, Y, mode='same')  # convolution in frequency domain

# Bring back to time domain for comparison
g_time = np.fft.ifft(G)  # inverse DFT
g_time = np.real_if_close(g_time)  # remove tiny imaginary errors

# Print results
print("\nTime-domain multiplication result:")
print(m)
print("\nFrequency-domain (convolution) → converted to time-domain result:")
print(g_time)

# Plot comparison
plt.figure(figsize=(6, 4))
plt.subplot(2, 1, 1)
plt.stem(np.real(m))
plt.title("Time-domain multiplication")

plt.subplot(2, 1, 2)
plt.stem(np.real(g_time))
plt.title("From Frequency-domain convolution (converted back)")

plt.tight_layout()
plt.show()
