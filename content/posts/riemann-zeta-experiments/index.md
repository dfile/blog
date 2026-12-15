---
title: "Experiments with the Riemann zeta function"
date: 2026-12-13
subjects: ["Math"]
---

H. M. Edwards' *Riemann's Zeta Function*, which is on my [Now page]({{< relref "/now" >}}), gives a historical account of Riemann's work and of the work around it by Chebyshev, Hadamard and de la Vallée Poussin, all aimed at estimating the prime counting function $\pi(x)$.

For a real number $x$, $\pi(x)$ is the number of primes less than or equal to $x$:

$$\pi(x) = \#\{\, p \le x : p \text{ prime} \,\}.$$

For example, $\pi(10) = 4$, counting $2, 3, 5, 7$.

![A staircase graph of the prime counting function for x from 0 to 100. It steps up by one at each prime, reaching 25 at x = 100.](prime-counting.png "The prime counting function up to 100. It jumps by one at each prime and reaches 25.")

## Functions connecting prime powers and zeta zeros

I learned about these two functions from Barry Mazur and William Stein's [*Prime Numbers and the Riemann Hypothesis*](https://www.cambridge.org/9781107101920).

The first is a sum over the prime powers $p^n \le 1000$:

$$-\sum_{p^n \le 1000} \frac{\log p}{p^{n/2}} \cos(t \log p^n).$$

It spikes at the heights $\gamma$ of the zeros $\tfrac{1}{2} + i\gamma$ of the zeta function, marked with dashed lines.

![A wiggly curve for t from 0 to 100. After large oscillations near t = 0, it settles into small ripples with a sharp peak at each dashed line, where the dashed lines mark the heights of the zeta zeros, starting near 14.1, 21.0 and 25.0.](prime_power_sum.png "A sum over prime powers up to 1000. The peaks line up with the heights of the zeta zeros.")

The second goes the other way. It is a sum over the heights $\gamma_1, \ldots, \gamma_{1000}$ of the first thousand zeros:

$$1 + \sum_{k=1}^{1000} \cos(\gamma_k \log s).$$

It spikes at the prime powers $s = p^n$, marked with dashed lines.

![A rapidly oscillating curve for s from 1.5 to 100 with sharp downward spikes, each one on a dashed line marking a prime power: 2, 3, 4, 5, 7, 8, 9, 11 and so on.](zero_sum.png "A sum over the first thousand zeta zeros. The spikes line up with the prime powers.")

## The explicit formula

The explicit formula, which goes back to Riemann's 1859 paper, ties the two functions together. It is cleanest in terms of Chebyshev's function

$$\psi(x) = \sum_{p^n \le x} \log p,$$

which jumps by $\log p$ at each prime power $p^n$. In the form von Mangoldt proved in 1895, for $x > 1$ not a prime power,

$$\psi(x) = x - \sum_{\rho} \frac{x^{\rho}}{\rho} - \log 2\pi - \tfrac{1}{2}\log\left(1 - x^{-2}\right),$$

where $\rho$ runs over the nontrivial zeros of the zeta function.

Since $\psi$ is a step function, it isn't differentiable at the prime powers. Considered as a distribution, though, it can be differentiated: its derivative is a sum of spikes, a point mass $\log p \cdot \delta_{p^n}$ at each prime power. Differentiating the formula term by term gives

$$\sum_{p^n} \log p \cdot \delta_{p^n} = 1 - \sum_{\rho} x^{\rho - 1} - \frac{1}{x(x^2 - 1)}.$$

Pairing each zero $\tfrac{1}{2} + i\gamma$ with its conjugate turns the sum over zeros into $2x^{-1/2} \sum_{\gamma > 0} \cos(\gamma \log x)$, which is where the second function above comes from.

This is an equality of distributions, with spikes at the prime powers on one side and waves indexed by the zeros on the other. Riemann had the formula decades before anyone could say precisely what that meant. The theory of distributions, or generalized functions, wasn't worked out until Laurent Schwartz's work in the late 1940s.

I learned a good way to think about distributions from Robert Strichartz's [*A Guide to Distribution Theory and Fourier Transforms*](https://www.worldscientific.com/worldscibooks/10.1142/5314), which compares measuring one to taking the temperature. You can't measure the temperature at exactly one place at exactly one instant: every thermometer reports an average over a small region and a short stretch of time. The collection of all possible thermometers, averaging over smaller and smaller regions of space and time, is the set of test functions, and a distribution is something you know only through those averages.

Mazur and Stein explain distributions a little, but mostly they use these sums to build intuition for them. I already knew about distributions, but these functions gave me a concrete sense of how the zeros of the zeta function relate to the prime powers.

I plan to come back and add some details about where these functions come from.
