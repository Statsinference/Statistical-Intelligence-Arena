# Survival IV for an error-contaminated covariate

## Research question

- **Primary domain.** `iv`
- **Keywords.** Proportional hazards; Measurement error; Nonlinear instrument; Censoring; Calibration subsample.
- **Question and intended use.** Recover the log-hazard coefficient of a true covariate that is measured with error, using a nonlinear instrument available for only part of the sample.
- **Behavior under test.** Substituting the noisy measurement into an ordinary Cox model attenuates the coefficient; the IV carries information about the hidden covariate despite a nonlinear relation.

## Study design and data source

- **Motivation and references.** Xiao Song and Ching-Yun Wang (2014), [*Proportional Hazards Model with Covariate Measurement Error and Instrumental Variables*](https://doi.org/10.1080/01621459.2014.896805), *JASA*, [public author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC4315262/), §5, first one-covariate simulation. The source's R is an instrument for an error-prone covariate, not a randomized treatment encouragement.
- **Status and provenance.** Uses the stated normal measurement-error scenario with variance 0.1 and calibration probability 0.5. Numerical coefficients and source baseline hazard are unchanged. Independent Python inverse-cumulative-hazard sampler; the paper does not supply a seed or exact normal-draw implementation.
- **Family scope.** One nonlinear-instrument survival measurement-error mechanism; varying sample size or seed does not create more mechanisms.
- **Population and sampling.** Independent subjects with hidden true covariate $`X`$, noisy observed $`W`$, a partially observed instrument $`R`$, right-censored event time and censoring indicator.

## DAG and identification

- **Variables and causal structure.** $`X`$ affects event time, noisy measurement and nonlinear instrument. Correlated $`\epsilon_1`$ and $`X`$ induce an extra association between $`R`$ and $`X`$, but instrument noise and measurement noise do not cause the event. Independent censoring and calibration selection complete the observed-data process.
- **DAG edges.** `X -> T, X -> W, X -> R, epsilon1 -> R, epsilon2 -> R, e -> W, T -> V, C -> V, T -> Delta, C -> Delta, eta -> R_obs`
- **Assumptions.** $`R\perp(T,C,e)\mid X`$; $`e`$ independent of $`X`$ and survival errors; $`C\perp T\mid X`$; calibration missingness $`\eta`$ independent of all subject variables; nonzero relevance of $`R`$ to $`X`$.

## Variables and data-generating process

- **Observed input.** $`W,R_{\mathrm{obs}},\eta,V,\Delta`$. The true $`X`$, full $`R`$, failure time $`T`$ and censoring time $`C`$ are hidden. $`R_{\mathrm{obs}}=0`$ when $`\eta=0`$ is a masked placeholder; the mask must be used.
- **Draw order.** Draw independent standard-normal roots and uniforms; correlate $`\epsilon_1`$ with $`X`$, construct $`R,W`$, sample survival time from the source hazard and censoring time, and mask $`R`$ according to $`\eta`$.

### Structural equations

- **Structural parents.** `X -> T, X -> W, X -> R, epsilon1 -> R, epsilon2 -> R, e -> W, T -> V, C -> V, T -> Delta, C -> Delta, eta -> R_obs`

```math
\begin{aligned}
X,\nu&\sim N(0,1)\text{ independently},\quad \epsilon_1=-0.3X+\sqrt{0.91}\nu,\\
\epsilon_2&\sim N(0,0.4),\quad e\sim N(0,0.1),\\
R&=0.5X^2+2X+1+0.5\epsilon_1+X\epsilon_1+\epsilon_2,\qquad W=X+e,\\
\lambda(t\mid X)&=e^{-2}t^{-1/2}e^{-X},\quad T=\left\{\frac{-\log U_T}{2e^{-2-X}}\right\}^2,\quad U_T\sim\mathrm{Unif}(0,1),\\
C&\sim\mathrm{Unif}(0,40),\quad V=\min(T,C),\quad\Delta=1\{T\le C\},\\
\eta&\sim\mathrm{Bernoulli}(0.5),\qquad R_{\mathrm{obs}}=\eta R.
\end{aligned}
```

All unqualified root draws above are independent. The source normal scenario specifies $`\mathrm{Var}(e)=0.1`$ and $`\mathrm{Var}(\epsilon_2)=0.4`$; the generator uses square roots as standard deviations. The paper also considers other error distributions and calibration fractions, which are outside this one mechanism.

| Symbol | Meaning | Setting |
| --- | --- | --- |
| $`R_{\mathrm{obs}},\eta`$ | Partially observed nonlinear IV and mask | Instrument observed when $`\eta=1`$. |
| $`W`$ | Error-prone covariate | $`X+e`$. |
| $`V,\Delta`$ | Observed time and event indicator | Right censoring at $`C`$. |
| $`X`$ | Hidden true covariate | Standard normal. |
| $`\theta`$ | Log-hazard coefficient of $`X`$ | $`-1`$. |

## Data-generating process and estimand

- **Estimand.** $`\theta=\beta_0=-1`$ in $`\lambda(t\mid X)=\lambda_0(t)\exp(\beta_0X)`$. It is a proportional-hazards coefficient, not a mean treatment effect.
- **Truth check.** The cumulative hazard is $`2e^{-2-X}\sqrt{t}`$; inversion yields the stated $`T`$ law. Thus the structural coefficient is exactly $`-1`$ independently of the observation mask. Verification checks mask, censoring and seeded replay.

## Benchmark comparison

- **Output and comparator.** Estimate the true-covariate Cox coefficient via the source's simple/GMM nonparametric correction methods, compared with naive Cox using $`W`$. Only observed columns are supplied.
- **Scoring and replication.** Bias, RMSE and interval coverage over independent samples. The packet does not reproduce the paper's estimators.

## Materials and access

- **Public materials.** DOI and public author manuscript; no paper text or code redistributed.
- **Reproduction and protected materials.** Independent standard-library generator and source-grounded analytic truth. Scientific reviewer should confirm the precise journal-version simulation scenario.
