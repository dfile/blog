---
title: "Equal temperament is a rounding error"
date: 2026-10-12
subjects: ["Music"]
sample: true
---

A perfect fifth, the interval that opens *Twinkle, Twinkle*, is a frequency ratio of $3/2$. Stack twelve of them and you should come back to the note you started on, seven octaves up. You don't, quite:

$$
\left(\tfrac{3}{2}\right)^{12} = \frac{531441}{4096} \approx 129.75 \quad\text{but}\quad 2^7 = 128.
$$

The gap, $531441/524288 \approx 1.0136$, is the **Pythagorean comma**. No tuning of a 12-note keyboard can make every fifth pure and still close the circle.

## Spreading the error evenly

Musicians measure intervals in *cents*, with 1200 cents to the octave, so a ratio $r$ is $1200 \log_2 r$ cents. The comma is about $23.46$ cents. Equal temperament shares it out evenly: every semitone is exactly $2^{1/12}$, and every fifth is narrowed by a twelfth of the comma.

| Interval | Just ratio | Just (cents) | Equal (cents) | Error |
|---|---:|---:|---:|---:|
| Fifth | 3/2 | 701.96 | 700 | −1.96 |
| Major third | 5/4 | 386.31 | 400 | +13.69 |
| Minor third | 6/5 | 315.64 | 300 | −15.64 |

The fifths come out almost perfect. The thirds absorb the damage: an equal-tempered major third is about a seventh of a semitone sharp. You can hear it as a slow beating when you hold a major chord on a piano.

## The trade

Equal temperament is a rounding scheme. It picks the one 12-note grid where every key is equally out of tune, and gets in return the freedom to modulate anywhere. The fifths barely move and the thirds take nearly all the error.
