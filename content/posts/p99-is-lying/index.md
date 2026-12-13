---
title: "Your p99 is lying: don't average percentiles"
date: 2026-11-21
subjects: ["Data science"]
sample: true
revisions:
  - date: 2026-11-29
    note: Rewrote the fix section around histogram merging.
---

Most dashboards that show latency across a fleet hide one arithmetic mistake. Each host reports its own 99th percentile, and the dashboard takes the average of those numbers. The result looks like a p99, but it isn't one.

## Two hosts, one service

Simulate a service with two hosts. Host A takes 90% of the traffic and is healthy. Host B takes the other 10% and is slow. The figures come from 100,000 synthetic requests:

| | Requests | p99 |
|---|---:|---:|
| Host A | 90,000 | 90 ms |
| Host B | 10,000 | 278 ms |
| Mean of the two p99s | | **184 ms** |
| p99 of all requests | 100,000 | **150 ms** |

![Two overlapping latency histograms on a log scale. Host A's requests cluster around 40 ms; host B's spread far wider into a long tail. A solid line marks the true p99 at 150 ms and a dashed line the averaged p99 at 184 ms.](latency-histogram.png "Synthetic latencies from two hosts. Averaging the per-host p99s overstates the tail here; with other traffic mixes it understates it.")

The averaged number is off by 34 ms here, and the error has no fixed sign. Weight the traffic differently and it understates the tail instead. A percentile is a property of the whole distribution. Taking the 99th percentile of each host's distribution throws away exactly the information you need to combine them.

## What to do instead

Keep the distribution, not the summary. If every host exports a histogram with the **same bucket boundaries**, merging is just adding the counts bucket by bucket, and the fleet p99 is read off the merged histogram:

```python
import numpy as np

def merged_quantile(counts: list[np.ndarray], edges: np.ndarray, q: float) -> float:
    """Quantile of the union of several histograms that share bucket edges."""
    total = np.sum(counts, axis=0)
    cdf = np.cumsum(total) / total.sum()
    i = int(np.searchsorted(cdf, q))
    return float(edges[i + 1])  # upper edge of the bucket holding the quantile
```

The answer is only as precise as the buckets, so choose boundaries that are dense around your SLO threshold. Exponential buckets, or a sketch such as DDSketch, keep the relative error bounded across the whole range.

## The rule

Percentiles don't add, average or merge. Counts do. Aggregate the counts, then take the percentile.
