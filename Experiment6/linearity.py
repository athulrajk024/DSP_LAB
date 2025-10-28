import numpy as np
import matplotlib.pyplot as plt

def dft(x):
    x = np.array(x, dtype=complex)
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        s = 0
        for n in range(N):
            a = -2j * np.pi * k * n / N   # 1j for imaginary unit
            s += x[n] * np.exp(a)
        X[k] = s
    return X

# Input sequences
x1 = eval(input("Enter the first sequence: "))
x2 = eval(input("Enter the second sequence: "))

# Convert to arrays
y1 = np.array(x1)
y2 = np.array(x2)

# Check linearity property
y = dft(2*y1 + 3*y2)
z = 2*dft(y1) + 3*dft(y2)

# Print results
print("\nDFT of (2x1 + 3x2):", y)
print("2*DFT(x1) + 3*DFT(x2):", z)
print("Difference (should be near zero):", y - z)

# Plot magnitude spectra
plt.figure(figsize=(8,5))
plt.subplot(2,1,1)
plt.stem(np.abs(y))
plt.title("DFT[2x1 + 3x2]")
plt.ylabel("|Y[k]|")

plt.subplot(2,1,2)
plt.stem(np.abs(z))
plt.title("2*DFT[x1] + 3*DFT[x2]")
plt.xlabel("Index k")
plt.ylabel("|Z[k]|")

plt.tight_layout()
plt.show()
