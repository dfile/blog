"""Regenerates latency-histogram.png for this post: python3 latency-histogram.py"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
a = rng.lognormal(np.log(40), 0.35, 90_000)  # host A: busy and healthy, 90% of traffic
b = rng.lognormal(np.log(70), 0.60, 10_000)  # host B: quiet and slow, 10% of traffic
pa, pb = np.percentile(a, 99), np.percentile(b, 99)
true = np.percentile(np.concatenate([a, b]), 99)
avg = (pa + pb) / 2
print(f"host A p99={pa:.0f}  host B p99={pb:.0f}  mean of p99s={avg:.0f}  true p99={true:.0f}")

plt.rcParams.update({"font.family": "Helvetica", "font.size": 11, "axes.edgecolor": "#9fb6dc",
                     "axes.labelcolor": "#14213d", "xtick.color": "#3a4767", "ytick.color": "#3a4767"})
fig, ax = plt.subplots(figsize=(8, 3.8), dpi=200)
bins = np.linspace(0, 400, 161)
ax.hist(a, bins=bins, color="#3d5a9c", alpha=.85, label="Host A (90% of requests)")
ax.hist(b, bins=bins, color="#c9883a", alpha=.9, label="Host B (10% of requests)")
ax.set_yscale("log")
top = ax.get_ylim()[1]
ax.axvline(true, color="#14213d", lw=1.4)
ax.text(true - 5, top * 0.3, f"true p99\n{true:.0f} ms", ha="right", va="top", color="#14213d", fontsize=10)
ax.axvline(avg, color="#14213d", lw=1.4, ls="--")
ax.text(avg + 5, top * 0.3, f"mean of host p99s\n{avg:.0f} ms", ha="left", va="top", color="#14213d", fontsize=10)
ax.set_xlabel("latency (ms)"); ax.set_ylabel("requests (log scale)")
for s in ["top", "right"]: ax.spines[s].set_visible(False)
ax.grid(axis="y", color="#d6e2f3", lw=.8); ax.set_axisbelow(True)
ax.legend(frameon=False, loc="upper right")
fig.tight_layout(); fig.savefig("latency-histogram.png")
