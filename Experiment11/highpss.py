import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as sp

def hanning(n, N):
    return (1 - np.cos(2 * np.pi * n / (N - 1))) / 2

def hamming(n, N):
    return 0.54 - 0.46 * np.cos(2 * np.pi * n / (N - 1))

def mfreq(b):
    w, h = sp.freqz(b, 1)
    db = 20 * np.log10(abs(h))
    plt.subplot(2, 1, 1)
    plt.plot(w / np.pi, db)
    plt.title("Magnitude Response (dB)")
    plt.grid(True)
    plt.subplot(2, 1, 2)
    hphase = np.unwrap(np.angle(h))
    plt.plot(w / np.pi, hphase)
    plt.title("Phase Response")
    plt.xlabel("Normalized Frequency (×π rad/sample)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def hpf(N, wc, win):
    a = (N - 1) / 2
    h = [wc / np.pi if i == a else (np.sin(np.pi * (i - a))-np.sin((i-a)*wc)) / (np.pi * (i - a)) for i in np.arange(0,N)]
    n = np.arange(N)
    wfunc = hanning(n, N) if win == 1 else hamming(n, N)
    hs = np.multiply(h, wfunc)
    mfreq(hs)

# --- Main ---
N = int(input("Enter N: "))
wc = float(input("Enter cutoff frequency (in radians, e.g., 0.4π → 1.256): "))
win = int(input("Choose window:\n1. Hanning\n2. Hamming\n"))
hpf(N, wc, win)




