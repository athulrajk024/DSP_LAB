import numpy as np
import matplotlib.pyplot as plt

def idft(X):
    X = np.array(X, dtype=complex)
    N = len(X)
    x = np.zeros(N, dtype=complex)
    for n in range(N):
        s = 0
        for k in range(N):
            a = 2j * np.pi * k * n / N   # positive sign for IDFT
            s += X[k] * np.exp(a)
        x[n] = s / N                    # divide by N for IDFT
    return x

# Input frequency sequence
X = eval(input("Enter the frequency sequence X(k) as a list (e.g. [10, -2+2j, -2, -2-2j]): "))

# Compute inverse DFT
x = idft(X)

# Display results
print("\nTime-domain sequence x(n):", x)
print("Real part:", np.real(x))
print("Imaginary part:", np.imag(x))

# Plot magnitude and phase
plt.subplot(2,1,1)
plt.stem(np.abs(x))
plt.xlabel("n")
plt.ylabel("|x[n]|")
plt.title("Magnitude Spectrum (IDFT)")
plt.grid()

plt.subplot(2,1,2)
plt.stem(np.angle(x))
plt.xlabel("n")
plt.ylabel("∠x[n] (radians)")
plt.title("Phase Spectrum (IDFT)")
plt.grid()

plt.show()


