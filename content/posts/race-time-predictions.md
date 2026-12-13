---
title: "Predicting a half marathon from a 10K"
date: 2026-09-20
subjects: ["Data science"]
sample: true
---

Pete Riegel's 1977 formula predicts a race time from another race:

$$
T_2 = T_1 \left( \frac{D_2}{D_1} \right)^{1.06}.
$$

The exponent is the interesting part. If it were $1$, you could hold your pace for any distance. At $1.06$, each doubling of the distance costs about 4% of your pace, since $2^{0.06} \approx 1.042$.

## A worked example

A 45:00 10K predicts a half marathon of

$$
45 \times \left( \frac{21.0975}{10} \right)^{1.06} \approx 45 \times 2.206 \approx 99.3 \text{ minutes},
$$

or about 1:39:17. Pace slows from 4:30 per kilometre to about 4:42.

```python
def riegel(t1_min: float, d1_km: float, d2_km: float, k: float = 1.06) -> float:
    return t1_min * (d2_km / d1_km) ** k

def fmt(minutes: float) -> str:
    s = round(minutes * 60)
    return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}"

print(fmt(riegel(45, 10, 21.0975)))  # 1:39:17
```

## Where it breaks

The formula was fitted on trained runners over distances from about 3.5 minutes to 4 hours. It gets optimistic over the marathon if your training stops at 10K distances. The exponent is really a measure of endurance, so a single number can't describe every runner.
