---
title: "Which primes are sums of two squares?"
date: 2026-12-08
subjects: ["Number theory"]
sample: true
---

Some primes split neatly into two squares: $5 = 1^2 + 2^2$, $13 = 2^2 + 3^2$, $41 = 4^2 + 5^2$. Others, like $7$, $11$ and $19$, never do. The pattern is one of the oldest theorems in number theory, and it has a proof short enough to fit in a single sentence.

## The pattern

Listing every prime below 60 that is a sum of two squares gives

$$
2,\ 5,\ 13,\ 17,\ 29,\ 37,\ 41,\ 53.
$$

Apart from $2$, every one of them leaves remainder $1$ on division by $4$. Fermat claimed the converse too:

\[
p = a^2 + b^2 \text{ for some integers } a, b \iff p = 2 \text{ or } p \equiv 1 \pmod 4.
\]

One direction is a two-line check. A square is $0$ or $1$ modulo $4$, so a sum of two squares is $0$, $1$ or $2$ modulo $4$, never $3$. The other direction is the interesting one.

## Zagier's one-sentence proof

Fix a prime $p = 4k + 1$ and consider the finite set

$$
S = \{(x, y, z) \in \mathbb{Z}_{>0}^3 : x^2 + 4yz = p\}.
$$

The map

$$
(x, y, z) \mapsto
\begin{cases}
(x + 2z,\ z,\ y - x - z) & \text{if } x < y - z, \\
(2y - x,\ y,\ x - y + z) & \text{if } y - z < x < 2y, \\
(x - 2y,\ x - y + z,\ y) & \text{if } x > 2y
\end{cases}
$$

sends $S$ to itself and undoes itself when applied twice. Because $p$ is prime, the boundary cases $x = y - z$ and $x = 2y$ never occur. A fixed point needs $x = y$ in the middle case, which forces $(x, y, z) = (1, 1, k)$, so there is exactly one.

Points that are not fixed pair off, so $|S|$ is odd. Now apply the simpler involution $(x, y, z) \mapsto (x, z, y)$. On a set of odd size it must have a fixed point, which means some $y = z$ and

$$
p = x^2 + 4y^2 = x^2 + (2y)^2.
$$

## Checking it by brute force

```python
from math import isqrt

def two_squares(p: int) -> tuple[int, int] | None:
    """Return (a, b) with a <= b and a*a + b*b == p, or None."""
    for a in range(1, isqrt(p // 2) + 1):
        b = isqrt(p - a * a)
        if a * a + b * b == p:
            return a, b
    return None

primes = [p for p in range(2, 60) if all(p % d for d in range(2, isqrt(p) + 1))]
print({p: two_squares(p) for p in primes if two_squares(p)})
# {2: (1, 1), 5: (1, 2), 13: (2, 3), 17: (1, 4), 29: (2, 5), 37: (1, 6), 41: (4, 5), 53: (2, 7)}
```

The proof shows a representation exists but says nothing about how to find one quickly. That question is next: Cornacchia's algorithm finds it in logarithmic time.
