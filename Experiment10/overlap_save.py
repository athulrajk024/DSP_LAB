import numpy as np
import matplotlib.pyplot as plt

# Input sequences
x = np.array(eval(input("Enter the input sequence x: ")))
h = np.array(eval(input("Enter the impulse response h: ")))

Lh = len(h)
L = int(input("Enter the block length L (new samples per block): "))

# Pad input at the beginning with (Lh - 1) zeros
x_padded = np.pad(x, (Lh - 1, 0))
N = len(x_padded)

# Initialize output
y = []

# Process blocks
for i in range(0, N - (Lh - 1), L):
    # Extract current block (of size L + Lh - 1)
    x_block = x_padded[i : i + L + Lh - 1]
    if len(x_block) < L + Lh - 1:
        # Zero-pad the last block if needed
        x_block = np.pad(x_block, (0, L + Lh - 1 - len(x_block)))
    
    # Linear convolution
    conv_block = np.convolve(x_block, h)
    
    # Discard first (Lh - 1) samples → valid part only
    y_block = conv_block[Lh - 1 : Lh - 1 + L]
    
    # Append valid part to output list
    y.extend(y_block)

# Convert to numpy array and trim to expected length
y = np.array(y[: len(x) + Lh - 1])

# Display result
print("Final output sequence y(n):", y)

# Plot
plt.stem(y)
plt.title("Output sequence using Overlap–Save method")
plt.xlabel("n")
plt.ylabel("y(n)")
plt.show()
