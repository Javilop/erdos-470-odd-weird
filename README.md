# A prime-factor bound for odd weird numbers

**Proposed partial result for [Erdős problem 470(i)](https://erdosproblemaday.com/problem/470).** [Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Finite checks](check.py) · [Source fingerprints](SOURCES.md)

Call an integer weird if the sum of its proper divisors exceeds it and no subset of those divisors sums to it. The question asks whether an odd weird number exists. We give necessary conditions for candidates with large least prime divisor. Both the existence question and the separate infinitude question remain open here.

## What the proof excludes

Let $y$ be the least prime divisor of a weird number $n$ and $k$ the number of its distinct prime divisors. Assume $y$ is sufficiently large.

* If every prime divisor has odd exponent, in particular if $n$ is squarefree, then **$k>y^{2.006}$**.
* For arbitrary exponents, if $k$ is below either threshold in the table, the stated constraints hold on primes $q$ occurring in $n$ to a **positive even** exponent.

| Condition | Window for $q$ | Sum of $1/q$ exceeds | Number of such primes exceeds |
| --- | --- | --- | --- |
| $k\le y^{2.006}$ | $y^{7/4}<q\le y^2$ | $1/2000$ | $y^{7/4}$ |
| $k\le y^{2.005}$ | $y^{9/5}<q\le y^2$ | $1/500$ | $y^{9/5}$ |

There is a further restriction for $k\le y^{2.07}$. Let $M$ contain all prime powers of $n$ with base at most $y^2$, at their full exponents. The integer $\gcd(M,\sigma(M))$ has at most three prime factors counted with multiplicity. There is no upper bound on the largest prime divisor in these statements. The proof gives no explicit starting value of $y$.

Abundance alone permits $k=y^{2+o(1)}$. Section 2 gives an infinite family of primitive abundant examples with $k=y^{2.005+o(1)}$ that skip a whole interval of primes. Their abundancy tends to 2 from above. The theorem forces them to be pseudoperfect.

## Review map

1. **Pages 2–3.** A bound on $k$ leaves a small reciprocal mass of missing primes below $y^2$. Two dyadic blocks suffice to build a divisor whose proper-divisor subset sums cover a central interval. The distance between successive attainable sums is much smaller than the endpoint loss.
2. **Page 4.** Add each prime at its full exponent. The maximum gap controls the first possible failure. A sufficiently large common factor of $M$ and $\sigma(M)$ would force either a representation or an impossibly small positive deficit divisible by that factor. This proves part 1 of Theorem 1 independently of the shifted-prime estimates.
3. **Page 5.** Count $p\mid q+1$ using Goldfeld's weighted estimate. Remove the lower and upper tails by Brun–Titchmarsh and the large sieve, respectively.
4. **Page 6.** Integrate the count. Missing $q$ cost their reciprocal mass. A present $q$ with odd exponent forces $p$ either to be absent or to divide the common factor. Each such $p$ costs at most $11/p$. This yields the stated constraints on even exponents.
5. **Page 7.** A general conversion from reciprocal mass to cardinality, scope, credits and references.

## Reproduce the finite checks

Use Python 3.9 or newer with its standard library. Run from this directory.

```sh
python3 -IB check.py
```

The program verifies strict numerical margins with rational arithmetic, the sieve denominator for 32 even multipliers, a 22-pair progression with endpoint loss 11627 and gap bound 800, and 16 full prime-power lifts by exact subset sums. It should finish with `Finite checks passed.` These examples illustrate finite steps. The asymptotic proof requires the cited theorems and the written argument. This is not a Lean formalization.

To validate the checked-in files before rebuilding, use `sha256sum --check SHA256SUMS` or `shasum -a 256 -c SHA256SUMS` on macOS. To typeset the note separately, use `mkdir -p build` followed by `tectonic --untrusted --outdir build paper.tex`. The deposited PDF was typeset with Tectonic 0.17.0. PDF metadata can change between builds.

## Attribution and related results

Javi Lopez coordinated the investigation. Astra (OpenAI Codex, GPT-6) developed and drafted the argument and prepared the finite checks. Another Codex agent reviewed an earlier version, checked the cited formulas and suggested localizing the even-exponent sum. We make no claim of independent human review or priority.

* [Benkoski and Erdős, 1974, pp. 620–621](https://www.renyi.hu/~p_erdos/1974-24.pdf#page=4) use central intervals and shifted primes for the consecutive prime construction. [pilum with OpenAI Codex, proof lines 42–61](https://github.com/plasma-ai/erdos/blob/14395a4a7365b2a9884b34bd8436f879cf6b9974/wiki/research/erdos_470/_index.md#L42-L61) gives the fixed-divisor prime-power lift adapted here. [Yi Yu's abstract](https://doi.org/10.5281/zenodo.24701743) describes a related cutoff for multiples of 1155.
* [Goldfeld, Theorem 1](https://www.math.columbia.edu/~goldfeld/PrimeShifts.pdf#page=1) and [Montgomery and Vaughan, Corollary 1 and Theorem 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=2) supply the analytic inputs for the count. [Larsen, Theorem 1](https://github.com/Larsen-Daniel/Erdos-318/blob/39139e2b16b65b478da842365196fa3cc68539dd/318.pdf) requires a fixed positive margin above abundancy 2. Here the margin may vanish.
* [Fang's search](https://arxiv.org/abs/2207.12906), [Kawane's first](https://erdosproblemaday.com/submission/csw73f) and [second submissions](https://erdosproblemaday.com/submission/mmuvsg), and [DerFredy's check](https://erdosproblemaday.com/submission/ehqj82) concern finite ranges, small numbers of factors or even numbers. We do not rely on their computational claims.
* A [claim by ziko](https://doi.org/10.5281/zenodo.18518571) would settle part (i) if correct. We could read the abstract only. [Plasma's record](https://github.com/plasma-ai/erdos/blob/14395a4a7365b2a9884b34bd8436f879cf6b9974/wiki/problems/divisors/E0470/claims/2026_02_07_ziko.md) reports an embargo. The claim is not used as a premise.

The [source list](SOURCES.md) records the exact material consulted, including the [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/1e83955247b4c9412e4bd6d6185f8ae467ef0070/FormalConjectures/ErdosProblems/470.lean#L38-L51).
