# Multiplicative treatment uptake with a weak exclusion restriction

## Research question

- **Primary domain.** `iv`
- **Keywords.** Multiplicative instrumental variable; Hidden confounding; Weak exclusion; Binary treatment; ATT.
- **Question and intended use.** Estimate the average treatment effect on the treated (ATT) when the instrument affects uptake multiplicatively and may affect the treated outcome directly, while the untreated potential outcome obeys exclusion. The task is an ATT, not a conventional LATE or CACE.
- **Behavior under test.** A standard two-arm exclusion assumption fails because Z enters Y1. The source's single-arm Wald identification uses the untreated arm and a no-Z-by-U-interaction assumption on the latent treatment risk. The latent U support is bounded here to make the source's exponential Bernoulli probability mathematically valid.

## Study design and data source

- **Motivation and references.** Liu, Park, Lee, Zhang, Yu and Robins (2026), [*The Multiplicative Instrumental Variable Model*](https://doi.org/10.1093/biomet/asag055), **Biometrika**. The [author preprint](https://arxiv.org/pdf/2507.09302), arXiv:2507.09302v3, physical PDF pp.4–6 gives Assumptions 1–4 and p.15 §4 gives the simulation. Crossref records the journal publication on 21 September 2026; the publisher PDF was inaccessible during this audit, so version equivalence remains to review. The paper uses X1,X2 independent $`\mathrm{Uniform}(0,1)`$, $`U\sim N(4,0.5^2)`$, binary Z and A, and Gaussian potential-outcome noise. **Declared adaptation:** replace U by that normal distribution truncated to `[2.1,6]`. The printed unbounded U makes the exponential treatment probability exceed 1 on a nonempty tail; the bounded law preserves the source's multiplicative structure and its positivity assumption. The paper reports ATT 3.164; the adapted population's independently recomputed target is about 3.165704. This proposal does not claim an exact reproduction.
- **Population and sampling.** Independent individuals with baseline X1,X2, hidden U and one binary instrument and treatment. A proposed table has 1,200 rows, one fixed scenario and independently seeded replicate tables. A smaller 128-row smoke check is supplied privately. Seeds and sample sizes are replications of one mechanism.

## DAG and identification

- **Variables and causal structure.** X1 and X2 are observed baseline causes of Z, A and Y. Hidden U causes A and Y. Z causes A and the treated potential outcome Y1; there is no Z-to-Y0 path. The outcome of an intervention A=a retains the naturally assigned Z. Independent potential-outcome errors are specified below rather than drawn as DAG nodes.
- **DAG edges.** `X1 -> Z, X2 -> Z, X1 -> A, X2 -> A, X1 -> Y, X2 -> Y, U -> A, U -> Y, Z -> A, Z -> Y, A -> Y`
- **Assumptions.** Consistency, no interference and iid rows; U independent of Z conditional on X; instrument relevance; Y0 independent of (A,Z) conditional on (X,U) and no direct Z-to-Y0 path. The multiplicative latent treatment propensity excludes a Z-by-U interaction on the log-risk scale. The bounded U law ensures treatment probabilities are strictly between 0 and 1 and uniformly positive. **The usual exclusion restriction for Y1 is deliberately not assumed.**

## Variables and data-generating process

- **Variables and observed input.** Estimators see numeric columns `X1,X2,Z,A,Y` only. U, both potential-outcome noises, the missing potential outcome and the truth are hidden. Each row is one independent subject.
- **Draw order and scenarios.** For every row draw X1,X2, then Z conditional on X, then U from the declared truncated normal independently of Z conditional on X, then A, independent $`\epsilon_0`$ and $`\epsilon_1`$, and finally Y. The sole `bounded_latent_u` scenario fixes all coefficients; no parameters are redrawn per table.

### Structural equations

- **Structural parents.** `X1 -> Z, X2 -> Z, X1 -> A, X2 -> A, X1 -> Y, X2 -> Y, U -> A, U -> Y, Z -> A, Z -> Y, A -> Y`

```math
X_1,X_2\overset{\mathrm{iid}}{\sim}\mathrm{Uniform}(0,1),\qquad
U\sim N(4,0.5^2)\mid 2.1\leq U\leq 6,\qquad
s=X_1+X_2.
```

```math
\begin{aligned}
Z\mid X &\sim\mathrm{Bernoulli}\{\mathrm{expit}(-1+s)\},\\
A\mid Z,X,U &\sim\mathrm{Bernoulli}\left[\exp\left\{Z(0.5+s/2)-s-U/4\right\}\right].
\end{aligned}
```

```math
\begin{aligned}
\epsilon_0,\epsilon_1 &\overset{\mathrm{iid}}{\sim}N(0,0.5^2),\\
Y^0 &=s\exp(U/6)+\epsilon_0,\\
Y^1(Z) &=(s+X_1X_2+Z)\exp(U/4)+\epsilon_1,\\
Y &=(1-A)Y^0+AY^1(Z).
\end{aligned}
```

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| $`i,n`$ | Independent person, table size | Proposed $`n=1{,}200`$; smoke $`n=128`$. |
| $`X_1,X_2,s`$ | Observed baseline covariates and sum | X1,X2 iid $`\mathrm{Uniform}(0,1)`$; $`s=X_1+X_2`$; drawn per row. |
| $`U`$ | Hidden confounder | Normal mean 4, SD 0.5, **truncated to [2.1,6] as adaptation**; independent of X and Z before treatment. |
| $`Z`$ | Observed binary instrument | Conditional probability $`\mathrm{expit}(-1+s)`$. |
| $`A`$ | Observed binary treatment | Conditional probability $`\exp\{Z(0.5+s/2)-s-U/4\}`$; with declared U support its range across support is inside (0,1). |
| $`\epsilon_0,\epsilon_1`$ | Hidden potential-outcome noises | Independent $`N(0,0.5^2)`$, also independent of X,U,Z and treatment draw. |
| $`Y^0,Y^1(Z),Y`$ | Potential and observed continuous outcomes | Equations above; direct Z term occurs only in Y1. Only Y is exported. |

## Data-generating process and estimand

- **Estimand.** Average treatment effect on the treated (ATT). $`\mathrm{ATT}=E\{Y^1(Z)-Y^0\mid A=1\}`$ under the naturally assigned Z in the adapted population; units are outcome units. This is neither a LATE nor an effect from treating Z as excluded in both potential outcomes.
- **Truth check.** Put $`w_1(X)=\mathrm{expit}(-1+s)`$, $`w_0=1-w_1`$, $`g_z(X)=\exp\{z(0.5+s/2)-s\}`$, and $`m_t=E\{\exp(tU)\}`$ under the truncated normal. Then $`P(A=1)=E_X\sum_z w_zg_zm_{-1/4}`$ and $`E[A(Y^1-Y^0)]=E_X\sum_z w_zg_z\{s+X_1X_2+z-sm_{-1/12}\}`$. The ratio is **3.1657038525** by analytic truncated-normal moments and deterministic two-dimensional Simpson integration; treatment prevalence is 0.2616146506. Independent 1000×1000 midpoint integration gives 3.165704105, difference 2.52e-7. The tolerance is 1e-6. The source's printed 3.164 is not used as truth for this adaptation.

## Benchmark comparison

- **Output and comparator.** Ask for a point estimate of the adapted ATT, with a 95% interval if supported. Compare a single-arm Wald estimator with the paper's efficient-influence-function method using only observed X1,X2,Z,A,Y. Conventional LATE estimates answer a different question and are not used as an ATT baseline.
- **Scoring and replication.** Propose 200 independently seeded 1,200-row tables; summarize bias and RMSE against 3.1657038525, and coverage and mean length if intervals are returned. Count nonfinite estimates, missed deadlines and failures alongside the metrics, over all attempted replicates. These are proposed future evaluations; the local contribution only smoke-tests generation and truth.

## Materials and access

- **Public materials.** The DOI and author preprint above. The publisher PDF and author code are not copied into this proposal. The adapted U bound, reason and recomputed truth are disclosed here.
- **Reproduction and protected materials.** The private packet `iv-liu-park-lee-2026-multiplicative-att-v1.zip` contains independently written standard-library generator, config, schema, truth and verification code, plus the local collector report. Run `python collect.py check contributions/iv-liu-park-lee-2026-multiplicative-att-v1 --run --n 128 --seed 1729` after copying the folder into the student collector. A named scientific reviewer must still check the source, assumptions and mechanism similarity; passing local checks does not grant acceptance.
