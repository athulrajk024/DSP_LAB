import numpy as np
import matplotlib.pyplot as plt

def dft_matrix(x):
    x = np.array(x, dtype=complex)
    N = len(x)
    k = np.arange(N).reshape((N, 1))  # column vector
    n = np.arange(N)                  # row vector
    W = np.exp(-2j * np.pi * k * n / N)
    X = W @ x                         # Matrix multiplication for DFT
    return X

# Input sequence
x = eval(input("Enter the sequence: "))

# Compute DFT
result = dft_matrix(x)
print("The DFT is:", result)

# Plot magnitude and phase
plt.subplot(2, 1, 1)
plt.stem(np.abs(result))
plt.title("DFT Magnitude and Phase")
plt.xlabel("Index (k)")
plt.ylabel("|X[k]|")

plt.subplot(2, 1, 2)
plt.stem(np.angle(result))
plt.xlabel("Index (k)")
plt.ylabel("Phase (radians)")

plt.tight_layout()
plt.show()
