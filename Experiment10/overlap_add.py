import numpy as np
import matplotlib.pyplot as plt

# Input sequences
x = np.array(eval(input("Enter the input sequence x: ")))
h = np.array(eval(input("Enter the impulse response h: ")))

# Lengths
Lx = len(x)
Lh = len(h)
L = int(input("Enter the block size: "))

# Effective block size for convolution
P = L + Lh - 1
y = np.zeros(Lx + Lh - 1)

# Overlap-Add Implementation
for i in range(0, Lx, L):
    x_block = x[i:i + L]
    x_pad = np.pad(x_block, (0, Lh - 1))  # pad to match convolution size
    x_convolve = np.convolve(x_pad, h)
    
    # Add overlapping parts
    y[i:i + len(x_convolve)] += x_convolve[:len(y) - i]

print("Final output sequence y(n):", y)

# Plot the result
plt.stem(y)
plt.title("Output sequence using Overlap-Add method")
plt.xlabel("n")
plt.ylabel("y(n)")
plt.show()
