---
title: "The bug a property-based test found in five lines"
date: 2026-11-02
subjects: ["Software"]
sample: true
---

Run-length encoding turns `"aaabcc"` into `[("a", 3), ("b", 1), ("c", 2)]`. It is small enough to write from memory and small enough to get wrong. Here is a version with a bug in it:

```python
def encode(s: str) -> list[tuple[str, int]]:
    out, run, count = [], None, 0
    for ch in s:
        if ch == run:
            count += 1
        else:
            if run is not None:
                out.append((run, count))
            run, count = ch, 1
    return out
```

A few example-based tests might well pass, depending on which examples you pick. A property-based test doesn't pick. It states what must hold for *every* input and lets the library search for a counterexample.

## Stating the properties

Two properties pin run-length encoding down almost completely:

1. **Round trip.** Decoding an encoding gives back the original string.
2. **Canonical form.** Adjacent runs never share a character, and every count is positive.

```python
from hypothesis import given, strategies as st

def decode(pairs: list[tuple[str, int]]) -> str:
    return "".join(ch * n for ch, n in pairs)

@given(st.text())
def test_round_trip(s):
    assert decode(encode(s)) == s

@given(st.text())
def test_canonical(s):
    pairs = encode(s)
    assert all(n > 0 for _, n in pairs)
    assert all(a != b for (a, _), (b, _) in zip(pairs, pairs[1:]))
```

Hypothesis fails the round trip immediately and *shrinks* the failure to the smallest input it can find, a one-character string like `"0"`. With one character in, nothing comes out, so the loop clearly never emits the final run. The fix is one line after the loop:

```python
    if run is not None:
        out.append((run, count))
```

## Why this works so well

The properties are easier to write than the function, and they don't share its blind spots. Writing the encoder, I was thinking about how runs *change*. The round-trip property doesn't care how. It only checks that nothing was lost.
