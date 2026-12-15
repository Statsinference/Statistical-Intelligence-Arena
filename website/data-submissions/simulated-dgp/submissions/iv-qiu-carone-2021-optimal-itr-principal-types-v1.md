# Optimal treatment rule under instrument-dependent nonadherence

## Research question

- **Primary domain.** `iv`
- **Keywords.** Binary IV; Principal compliance types; Individualized treatment rule; Binary outcome.
- **Question and intended use.** Estimate the mean benefit of the best rule assigning binary treatment from observed covariates, relative to treating nobody, when uptake and effect modification share a hidden cause.
- **Behavior under test.** Instrument encouragement helps recover the covariate-specific treatment contrast despite hidden effect modification and imperfect adherence.

## Study design and data source

- **Motivation and references.** Hongxiang Qiu, Marco Carone, Ekaterina Sadikova, Maria Petukhova, Ronald C. Kessler and Alexander R. Luedtke (2021), [*Optimal Individualized Decision Rules Using Instrumental Variable Methods*](https://doi.org/10.1080/01621459.2020.1745814), *JASA*, [public author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC7959164/), §5, first simulation. The [published correction](https://doi.org/10.1080/01621459.2021.1969237) changes the constrained encouragement-rule resource condition and a gradient for an encouragement-rule estimand; neither is used for this unconstrained treatment-rule ATE. The printed treatment-generation notation still needs checking against the source code.
- **Status and provenance.** Source first simulation equations, including conditional IV propensity, latent compliance probabilities and Bernoulli potential outcomes. The source reports optimal-rule ATE approximately 0.123; deterministic integration of the displayed law gives 0.12331705, used as the scalar truth with numerical tolerance.
- **Family scope.** One principal-type IV policy mechanism; varying sample size and seed does not create additional mechanisms.
- **Population and sampling.** Independent subjects with three baseline covariates, latent binary confounder, randomized IV conditional on baseline, monotone treatment uptake and binary outcome.

## DAG and identification

- **Variables and causal structure.** $`W`$ governs IV propensity, adherence and outcome; hidden $`U`$ governs adherence and modifies the treatment effect. $`Z`$ changes treatment through compliance type and has no direct outcome path.
- **DAG edges.** `W -> Z, W -> A, W -> Y, U -> A, U -> Y, Z -> A, A -> Y`
- **Assumptions.** $`Z\perp(U,Y(0),Y(1),A(0),A(1))\mid W`$, exclusion, monotonicity, consistency, no interference and conditional positivity. The source imposes further conditions for identifying the optimal ITR ATE; they must be checked in review.

## Variables and data-generating process

- **Observed input.** $`W_1,W_2,W_3,Z,A,Y`$; binary $`U`$, compliance type and potential outcomes are hidden.
- **Draw order.** Draw $`W`$ and $`U`$ independently, then IV conditional on $`W`$; draw a principal compliance type conditional on $`W,U`$, form $`A`$, then draw observed binary outcome conditional on $`A,W,U`$.

### Structural equations

- **Structural parents.** `W -> Z, W -> A, W -> Y, U -> A, U -> Y, Z -> A, A -> Y`

```math
\begin{aligned}
W_1&\sim\mathrm{Unif}(-1,1),\quad W_2,U\sim\mathrm{Bernoulli}(1/2),\quad W_3\sim N(0,1),\\
P(Z=1\mid W)&=\mathrm{expit}(2.5W_1+0.5W_2W_3),\quad s=W_1-W_2+0.7W_3,\\
p_C(W,U)&=0.9\{\mathrm{expit}(2+s)-\mathrm{expit}(s)\},\\
p_{AT}(W,U)&=0.9\,\mathrm{expit}(s)+0.05+0.1(U-0.5),\\
p_{NT}(W,U)&=1-p_C-p_{AT},\\
A&=1\{\mathrm{type}=AT\text{ or }(\mathrm{type}=C\text{ and }Z=1)\},\\
P\{Y(a)=1\mid W,U\}&=\mathrm{expit}(2aW_1+0.2W_2-0.5W_3+0.5aU),\quad a\in\{0,1\}.
\end{aligned}
```

Root draws not linked above are independent. $`C,AT,NT`$ denote complier, always-taker and never-taker. The source's printed $`2A\mid Z,W,U\sim\mathrm{Bern}(\cdot)`$ is inconsistent with the stated binary $`A`$ and principal-type probabilities; this implementation follows its explicit compliance-type law and $`P(A=1\mid Z,W,U)`$ equation. Scientific review should confirm the intended coding against author code.

| Symbol | Meaning | Setting |
| --- | --- | --- |
| $`W_1,W_2,W_3`$ | Observed baseline features | Uniform, Bernoulli, normal. |
| $`Z`$ | Binary encouragement | Depends only on $`W`$. |
| $`U`$ | Hidden confounder/effect modifier | Bernoulli(0.5). |
| $`A`$ | Endogenous received treatment | Binary, monotone in $`Z`$. |
| $`Y`$ | Binary outcome | Bernoulli potential-outcome risk. |
| $`\theta`$ | Optimal ITR ATE versus treating none | Approximately 0.12331705. |

## Data-generating process and estimand

- **Estimand.** $`\theta=E[\max\{\Delta(W),0\}]`$, with $`\Delta(w)=E_U[P\{Y(1)=1\mid w,U\}-P\{Y(0)=1\mid w,U\}]`$. The optimal rule treats when $`\Delta(W)>0`$; the reference rule treats nobody. This is the source's unrestricted optimal-ITR ATE, not a constant treatment coefficient.
- **Truth check.** Deterministic midpoint integration over $`W_1\in[-1,1]`$ and $`W_3\in[-8,8]`$, exact sums over binary $`W_2,U`$, gives 0.12331705. Grids 801² and 1601² differ by less than $`2\times10^{-8}`$; Gaussian tails beyond 8 contribute negligibly. The verifier uses an independent coarser grid and checks source's rounded 0.123.

## Benchmark comparison

- **Output and comparator.** Estimate an optimal ITR and its ATE with IV-based methods; compare with a rule trained under the invalid no-hidden-confounding assumption. Only observed columns are given.
- **Scoring and replication.** Bias and RMSE for the optimal-rule ATE, interval coverage and policy regret across fresh samples. No source estimator result is claimed to have been reproduced.

## Materials and access

- **Public materials.** DOI, public author manuscript and correction notice; no source text or author code redistributed.
- **Reproduction and protected materials.** Independent standard-library generator and deterministic truth integration. The correction does not change this unconstrained treatment-rule estimand; reviewer should still resolve the paper's `2A` notation against `generate_data.R` before acceptance.
