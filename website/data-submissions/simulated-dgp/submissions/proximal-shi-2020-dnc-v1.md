# Double-negative-control adjustment for categorical unmeasured confounding

## Research question

- **Primary domain.** `proximal`
- **Keywords.** Categorical latent confounding; Double negative controls; Multiply robust estimation; Covariate interaction
- **Question and intended use.** Can methods recover a population treatment risk difference when a binary latent confounder jointly affects treatment, a negative-control exposure, a negative-control outcome, and the primary outcome? This is a public teaching and benchmark candidate based on the Section 4 simulation in Shi et al. (2020). The inferential task is ATE estimation using the observed table `(X,A,Z,W,Y)`.
- **Behavior under test.** The design tests whether proximal and double-negative-control estimators use both proxies to reduce bias from categorical unmeasured confounding. It also tests robustness when nuisance models for the proxy, treatment, and outcome distributions are misspecified. These features matter because ordinary adjustment for observed `X` leaves the latent `U` confounding path open.

## Study design and data source

- **Motivation and references.** [Shi, Miao, Nelson, and Tchetgen Tchetgen (2020), *Multiply robust causal inference with double-negative control adjustment for categorical unmeasured confounding*](https://doi.org/10.1111/rssb.12361), Section 4, JRSS-B 82(2), 521-540. The paper reports 4000 samples of size 2000 and an ATE of 0.07 on the risk-difference scale. The authors' public [simulation driver](https://github.com/shixu0830/NegativeControlCategorical/blob/bf46a66c7198ba02017e29e0b1e03a18ab99d5f8/Simulation_Table1/NegCtrl_Simulation.R) and [data-generation functions](https://github.com/shixu0830/NegativeControlCategorical/blob/bf46a66c7198ba02017e29e0b1e03a18ab99d5f8/Simulation_Table1/functions.R) use `runif(0,1)` for the covariates; the `rnorm` call is commented out, while the published journal Section 4 says `N(0,1)`. The supplied arXiv:1808.04906v3 PDF p.17 already says `Uniform[0,1]`. This proposal follows the Uniform law shared by that preprint and the pinned executable code, and flags the journal/preprint difference for review. Python reproduces the probability law with a different RNG, not the exact R random stream.
- **Population and sampling.** Each row is one iid individual. The source comparison uses `n=2000` per table and 4000 tables with seeds 1 through 4000. A local smoke check uses 128 rows and seed 1729. There are no clusters, repeated measures, or interference. The author-code sampling factorization is `A | X`, `Z | A,X`, and `U | A,Z,X`; this is a factorization of the observational joint law and does not imply that latent `U` is caused by observed treatment.

## DAG and identification

- **Variables and causal structure.** `X1,...,X8` are observed baseline covariates and `X78=X7*X8` is an observed deterministic interaction. `A` is treatment, `Z` is the negative-control exposure, `W` is the negative-control outcome, and `Y` is the observed binary outcome. `U` is an unobserved binary confounder. `intercept=1` is an observed design column retained from the author code. The causal graph has `X` and `U` as shared causes of `A,Z,W,Y`, `Z -> A`, and `A -> Y`. Estimators receive only `intercept,X1,...,X8,X78,A,Z,W,Y`; they never receive `U`, `Y(0)`, or `Y(1)`.
- **DAG edges.** `X -> A, X -> Z, X -> W, X -> Y, U -> A, U -> Z, U -> W, U -> Y, Z -> A, A -> Y`
- **Assumptions.** The source negative-control exclusions are `Y(a,z)=Y(a)` and `W(a,z)=W`. Identification also uses latent ignorability `(Z,A) independent of (Y(a),W) given (U,X)`, consistency, and positivity for all `(A,Z)` given `X`. The categorical-proxy rank condition requires `P(W|U,X)` and `P(U|Z,A,X)` to have full rank. Here `Z`, `W`, and `U` are binary; the source probabilities give a 0.5 contrast in `W` across `U` and nonzero variation in `U` across `Z` at each treatment level. The paper/code covariate-distribution discrepancy remains a review item.

## Variables and data-generating process

- **Variables and observed input.** The table grain is one individual. Observed columns, in order, are `intercept, X1, X2, X3, X4, X5, X6, X7, X8, X78, A, Z, W, Y`. `intercept` is fixed at 1. Each `Xj` and `X78` is in `[0,1]`; `A,Z,W,Y` are binary. `U` and both potential outcomes are latent/internal and are excluded from the output.
- **Draw order and scenarios.** There is one source-code scenario, `author_code_uniform`; all coefficients are fixed. For each row, draw eight independent `Uniform(0,1)` covariates, form `X78`, then draw `A`, `Z|A,X`, and `U|A,Z,X` from the Bernoulli laws below. Draw `W|U,X`, draw the two internal potential outcomes conditional on `U,X`, and reveal only `Y=Y(A)`. Random draws are independent across individuals and use a NumPy `Generator(PCG64(seed))` in the local implementation. No parameters are randomly drawn at table level.

### Structural equations

- **Structural parents.** `X -> A, X -> Z, X -> W, X -> Y, U -> A, U -> Z, U -> W, U -> Y, Z -> A, A -> Y`

For each individual, let `I=1`, `Xj iid Uniform(0,1)` for `j=1,...,8`, and `X78=X7*X8`. Set `x=(I,X1,...,X8,X78)`, `alpha=(-0.01,-0.01,...,-0.01,0.2)` with eight `-0.01` coefficients for `X1,...,X8`, and `beta=(-1,-0.1,...,-0.1)` with nine `-0.1` coefficients for `X1,...,X8,X78`. Define `expit(t)=1/(1+exp(-t))`, `eta=alpha^T x`, and `b(X)=expit(beta^T x)`. The full conditional sampling laws are:

```math
A\mid X \sim \mathrm{Bernoulli}\{\mathrm{expit}(\eta)\},\qquad
Z\mid A,X \sim \mathrm{Bernoulli}\{\mathrm{expit}(\eta-0.2A)\},
```

```math
U\mid A,Z,X \sim \mathrm{Bernoulli}(0.4Z+0.4AZ),\qquad
W\mid U,X \sim \mathrm{Bernoulli}\{b(X)+0.5U\},
```

```math
Y(0)\mid U,X \sim \mathrm{Bernoulli}\{b(X)\},\qquad
Y(1)\mid U,X \sim \mathrm{Bernoulli}\{b(X)+0.25U\},\qquad
Y=AY(1)+(1-A)Y(0).
```

The `U|A,Z,X` expression is the source code's observational-joint factorization. It is not interpreted as a causal arrow from `A` or `Z` to `U`; the causal interpretation uses the induced joint law with latent `U` as a shared cause. Bernoulli draws are conditionally independent given the variables in their displayed laws.

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| `I` | Design intercept | Fixed at 1; retained as an observed design column. |
| `X1,...,X8` | Baseline covariates | Independent `Uniform(0,1)` draws for each individual. |
| `X78` | Covariate interaction | `X7*X8`; deterministic, observed, and included in assignment and outcome indices. |
| `x` | Design vector | `(I,X1,...,X8,X78)`, length 10. |
| `alpha` | Assignment coefficients | `(-0.01,-0.01,...,-0.01,0.2)`; eight `-0.01` coefficients for `X1,...,X8` and `0.2` for `X78`. |
| `beta` | Baseline outcome coefficients | `(-1,-0.1,...,-0.1)`; nine `-0.1` coefficients for `X1,...,X8,X78`. |
| `eta`, `b(X)` | Logistic indices | `eta=alpha^T x`; `b(X)=expit(beta^T x)`. |
| `A`, `Z` | Treatment and negative-control exposure | `Pr(A=1\|X)=expit(eta)`; `Pr(Z=1\|A,X)=expit(eta-0.2A)`. |
| `U` | Latent binary confounder | `Pr(U=1\|A,Z,X)=0.4Z+0.4AZ`; not included in the observed table. |
| `W` | Negative-control outcome | `Pr(W=1\|U,X)=b(X)+0.5U`; has no `A` or `Z` parent. |
| `Y(0),Y(1),Y` | Potential and observed primary outcomes | `Pr(Y(0)=1\|U,X)=b(X)`; `Pr(Y(1)=1\|U,X)=b(X)+0.25U`; observe `Y=Y(A)`. |
| `epsilon_A,...,epsilon_Y` | Bernoulli disturbances | Independent row-level draws conditional on the listed parents; the implementation uses NumPy PCG64 with the supplied seed. |

## Data-generating process and estimand

- **Estimand.** ATE. $\Delta=E[Y(1)-Y(0)]$ on the population risk-difference scale. Since $E[Y(1)-Y(0)\mid U,X]=0.25U$, the target is $0.25E[U]$ under the induced source population law.
- **Truth check.** Let `p=expit(eta)`, `q0=expit(eta)`, and `q1=expit(eta-0.2)`. Marginalizing `A` and `Z` gives `E[U|X]=0.4{(1-p)q0+2p q1}` and therefore `ATE=0.1 E[(1-p)q0+2p q1]`. Integrate over `X1,...,X6` through the Irwin-Hall(6) density and over `X7,X8~Uniform(0,1)` using 64-point Gauss-Legendre quadrature on each unit interval. The local independent calculation is `0.0700287167392931`; the paper reports `0.07` rounded. The included verifier uses a separate fixed-seed Monte Carlo integration of `0.25U` and checks agreement with the published rounded truth.

## Benchmark comparison

- **Output and comparator.** Each estimator returns an ATE point estimate and a 95% confidence interval using the same observed replicate table. Recreate the paper's three semiparametric estimators (`Delta_1`, `Delta_2`, `Delta_3`), plug-in maximum-likelihood estimator, and multiply robust estimator. A conventional `A`-on-`X` g-formula may be included as a diagnostic baseline; it receives the same table and ignores `Z,W`.
- **Scoring and replication.** Use 4000 attempted tables of size 2000, one fixed seed per table, and the same table for every method. Report bias, variance, relative bias, MSE, 95% coverage, interval length, convergence failures, and the denominator for every metric. Show the five source nuisance-model specifications separately; if an overall summary is added, weight those specifications equally. The paper notes a 5% tail trim for extreme MLE values in its second scenario; report untrimmed results and a source-comparable trimmed summary separately, with the trim rule stated.

## Materials and access

- **Public materials.** The DOI and pinned author-code links above are public sources. The repository code has no explicit license and is linked for review rather than redistributed. No restricted data or paper PDF is part of this proposal or ZIP.
- **Reproduction and protected materials.** The local contribution folder contains the Python generator, exact configuration, deterministic truth routine, independent verifier, and schema. From the `DGP_学生参考包` directory, run `python collect.py check ../DGP/P1/proximal-shi-2020-dnc-v1 --run --n 128 --seed 1729`. The package's Python RNG is pinned by NumPy PCG64 and the seed; it reproduces the probability law, not R's exact random-number stream. The complete 4000-table benchmark comparison is proposed for reviewer reproduction and has not been run as part of this local contribution check.
