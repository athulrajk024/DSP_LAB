import numpy as np
import matplotlib.pyplot as plt

def cross_correlate(x, y):
    N = len(x)
    len_y = 2 * N - 1
    crosscorrelation = np.zeros(len_y)
    lag = np.arange(-(N - 1), N)

    for i in range(len_y):
        m = lag[i]   # lag value
        s = 0
        # adjust starting and ending indices to avoid out-of-range access
        start_n = max(0, m)
        stop_n = min(N - 1, N - 1 + m)
        for n in range(start_n, stop_n + 1):
            s += x[n] * y[n - m]   # main cross-correlation formula
        crosscorrelation[i] = s

    return crosscorrelation

# Input sequences
x = np.array([1, 2, 3])
y = np.array([3, 2, 1])

# Compute cross-correlation
cross = cross_correlate(x, y)

# Print results
print("Cross-correlation values:")
print(cross)

# Plot
plt.stem(np.arange(-(len(x) - 1), len(x)), cross)
plt.title("Cross-Correlation r_xy[m]")
plt.xlabel("Lag m")
plt.ylabel("r_xy[m]")
plt.grid(True)
plt.show()
