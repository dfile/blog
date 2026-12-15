"""Regenerates prime-counting.png for this post: python3 prime-counting.py"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

X = 100
sieve = np.ones(X + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(X ** .5) + 1):
    if sieve[i]: sieve[i * i::i] = False
primes = np.nonzero(sieve)[0]

plt.rcParams.update({"font.family": "Helvetica", "font.size": 11, "axes.edgecolor": "#9fb6dc",
                     "axes.labelcolor": "#14213d", "xtick.color": "#3a4767", "ytick.color": "#3a4767"})
fig, ax = plt.subplots(figsize=(8, 3.6), dpi=200)
xs = np.concatenate([[0], primes, [X]])
ys = np.concatenate([[0], np.arange(1, len(primes) + 1), [len(primes)]])
ax.step(xs, ys, where="post", color="#3d5a9c", lw=1.6)
ax.plot(primes, np.arange(1, len(primes) + 1), "o", ms=3, color="#3d5a9c")
ax.set_xlim(0, X); ax.set_ylim(0, 27)
ax.set_xlabel("x"); ax.set_ylabel(r"$\pi(x)$")
for s in ["top", "right"]: ax.spines[s].set_visible(False)
ax.grid(color="#d6e2f3", lw=.8); ax.set_axisbelow(True)
fig.tight_layout(); fig.savefig("prime-counting.png")
print(f"pi({X}) = {len(primes)}")
