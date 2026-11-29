# Nie–Wager Setup C: constant CATE under nonlinear confounding

## Research question

- **Primary domain.** cate
- **Keywords.** Confounding; Constant treatment effect; Nonlinear baseline; Limited overlap; Irrelevant covariates
- **Question and intended use.** Candidate for evaluation: estimate the conditional average treatment effect at a prespecified profile in a confounded observational simulation.
- **Behavior under test.** Recover a constant nonzero treatment effect despite nonlinear prognostic structure and nonrandom assignment. This tests whether nuisance estimation creates spurious heterogeneity or bias; it is not a zero-effect design.

## Study design and data source

- **Motivation and references.** Nie, X. and Wager, S. (2021), [Quasi-oracle estimation of heterogeneous treatment effects](https://doi.org/10.1093/biomet/asaa076), Biometrika 108(2), 299–319. Reconstruction uses [arXiv:1712.04912v4 (2020-08-06)](https://arxiv.org/pdf/1712.04912v4), Section 6.1 p.15 common generation law and p.16 Setup C, both unnumbered; Figure 3 p.18 and Appendix B Table 3 p.45 support the selected parameter combination. The figure caption and table disagree on the largest noise scale; neither disputed extreme is implemented. The source mechanism is retained; W is renamed A, a fixed query replaces the source test-set evaluation, and independent Python innovations are used. Only Setup C is included.
- **Population and sampling.** Synthetic independent individuals, one row per unit, no interference or clustering. Source sizes are 500 or 1000 and dimensions 6 or 12. This case uses one source-reported setting with fixed dimension six; exact selected settings are in the private config. Other settings are not implemented.

## DAG and identification

- **Variables and causal structure.** X1 is prognostic only; X2 and X3 are measured pretreatment confounders. X4–X6 are inactive observed covariates. A is binary treatment and Y continuous outcome. Covariates precede treatment, then outcome. Treatment and outcome innovations are unobserved and independent; no shared latent confounder. This graph represents the sole declared scenario.
- **DAG edges.** `X2 -> A, X3 -> A, X1 -> Y, X2 -> Y, X3 -> Y, A -> Y`
- **Assumptions.** Consistency, well-defined treatment, iid units, no interference and conditional exchangeability given all X (source Section 2, Assumption 1). Independent innovations implement these conditions. Pointwise positivity holds for every finite covariate profile, but there is no uniform positive overlap bound on the unbounded Gaussian support. No intentional violation of pointwise identification; no propensity clipping. The continuous conditional-mean version specifies the pointwise target.

## Variables and data-generating process

- **Variables and observed input.** Each estimator receives the same numeric individual-level table `X1`, `X2`, `X3`, `X4`, `X5`, `X6`, `A`, `Y` and common query metadata. X columns are dimensionless real-valued normals, A is binary, Y is real-valued in simulated outcome units. No oracle nuisance functions, disturbances, potential outcomes or individual effects appear as columns.
- **Draw order and scenarios.** Draw six independent normal covariates per person, evaluate the propensity and draw binary treatment, evaluate baseline and effect, draw independent normal outcome disturbance, and construct Y. One declared scenario (`original`) uses the selected source parameter combination and a benchmark-specific fixed query. Table size, noise scale and query are fixed across tables; replicate seeds vary. No table-level random parameters or added mechanisms.

### Structural equations

- **Structural parents.** `X2 -> A, X3 -> A, X1 -> Y, X2 -> Y, X3 -> Y, A -> Y`

$$
X_{ij} \sim N(0,1),\quad i=1,\ldots,n,\quad j=1,\ldots,d,\quad d=6.
$$

$$
e(x)=1/[1+\exp(x_2+x_3)].
$$

$$
A_i\mid X_i \sim B(1,e(X_i)).
$$

$$
b(x)=2\log(1+\exp(x_1+x_2+x_3)),\quad \tau(x)=1.
$$

$$
\epsilon_{Y,i} \sim N(0,1),\quad Y_i=b(X_i)+(A_i-0.5)\tau(X_i)+\sigma\epsilon_{Y,i}.
$$

$$
\mu_0(x)=2\log(1+\exp(x_1+x_2+x_3))-0.5.
$$

$$
\mu_1(x)=2\log(1+\exp(x_1+x_2+x_3))+0.5.
$$

All covariate components are independent across coordinates and individuals. Treatment is drawn conditionally on the covariates with an independent random innovation; outcome disturbances are independent of covariates and treatment and across individuals. B(1,p) denotes a Bernoulli draw with success probability p. The implementation uses an independent uniform random draw internally for each treatment. The displayed coefficients and constant effect are public source equations, not hidden benchmark outputs. Selected evaluation settings and query are reserved for private review.

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| $i$, $j$ | Individual and covariate indices | $i=1,\ldots,n$; $j=1,\ldots,d$. |
| $n$, $d$ | Table size and dimension | A source-reported sample size selected privately; $d=6$ for fixed schema. |
| $N$, $B$ | Distribution notation | Normal (mean, variance); binomial (trial count, success probability). |
| $X_i$, $X_{ij}$, $x$, $x_j$ | Covariate vector, components and profile | Independent $N(0,1)$ components; X1–X3 active, X4–X6 inactive. |
| $e(x)$ | Treatment propensity | $1/[1+\exp(x_2+x_3)]$; no trimming. |
| $A_i$, $a$ | Observed treatment and intervention level | $A_i$ drawn from $B(1,e(X_i))$ given X; $a=0$ or $1$. |
| $b(x)$ | Centered baseline, not control mean | $2\log(1+\exp(x_1+x_2+x_3))$. |
| $\tau(x)$ | CATE function | Constant 1, as specified in the public source. |
| $\epsilon_{Y,i}$ | Outcome disturbance | Independent $N(0,1)$, unobserved. |
| $\sigma$ | Noise standard deviation | Positive fixed source setting; exact selection in private config. |
| $Y_i$ | Continuous observed outcome | $b(X_i)+(A_i-0.5)\tau(X_i)+\sigma\epsilon_{Y,i}$; simulated outcome units. |
| $\mu_0(x)$ | Control-arm mean | $2\log(1+\exp(x_1+x_2+x_3))-0.5$. |
| $\mu_1(x)$ | Treatment-arm mean | $2\log(1+\exp(x_1+x_2+x_3))+0.5$. |
| $Y(a)$ | Potential outcome | Replace A with a in the outcome equation; not jointly observed. |
| $x^*$ | Fixed evaluation profile | Six finite coordinates; benchmark adaptation, supplied privately and shared at evaluation. |

Three covariates enter the outcome, two of these also enter treatment, and no covariate modifies the treatment effect. The remaining three are inactive. This is not high-dimensional relative to source sample sizes. Logistic propensity and the softplus baseline are nonlinear; the baseline is nonadditive with mixed curvature, but there is no explicit product term or treatment-effect modification. The metadata interaction flag uses the explicit-product/effect-modification convention.

## Data-generating process and estimand

- **Estimand.** CATE (conditional average treatment effect), $\tau(x^*)=E[Y(1)-Y(0)\mid X=x^*]$. Treatment 1 minus control 0 at the fixed profile in the source superpopulation, in outcome units; no mediator or time horizon. Under the stated assumptions, the target equals the difference of observed arm conditional means.
- **Truth check.** Substitute the two treatment levels in the outcome equation and subtract the displayed arm means; the common baseline cancels, yielding the source constant effect. This is an exact analytical result, with zero representation error for the integer. Independently calculate the two means with 60-digit Decimal arithmetic, check covariate-profile invariance and a zero-treatment-path diagnostic, and replay 32 rows using separately expressed equations. The diagnostic is not a declared scenario. Checks share source equations/config; row replay shares RNG and draw order. They do not constitute independent human reproduction. The constant effect is public in the cited mechanism; selected query and actual check evidence are private.

## Benchmark comparison

- **Output and comparator.** Return a scalar CATE estimate at the common query and optionally a 95% confidence interval. Proposed baseline: separate ordinary least-squares regressions with intercept and all six covariates in each arm, subtracting predictions at the query. This intentionally simple baseline may miss nonlinear prognostic structure. All methods receive the same observed table and query, not oracle nuisance functions or reference values.
- **Scoring and replication.** Proposed, not run: 1,000 attempted tables in the sole scenario (weight one). Maintainers select a private master seed and use unique deterministic replicate seeds (master seed plus replicate index). Reuse each table and query across methods. Report bias and RMSE among successful finite estimates, number of successes and failure rate over all attempts; no silent retries. For interval-producing methods report nominal 95% coverage and mean length among valid intervals, interval failure rate and coverage over all attempts counting invalid/missing intervals as noncoverage. If no estimates succeed, bias/RMSE are undefined. Interval metrics are not applicable to methods without intervals. No benchmark or bootstrap experiments were run.

## Materials and access

- **Public materials.** [Journal DOI](https://doi.org/10.1093/biomet/asaa076), [versioned preprint](https://arxiv.org/abs/1712.04912v4), [author repository](https://github.com/xnie/rlearner). The preprint and Appendix B are the verified source; DOI and journal PDF access attempts failed. Separate publisher supplement and pinned author experiment commit are missing. Links do not confer redistribution permission; rights and deduplication remain pending. Independent AI-assisted reconstruction, no paper PDF or author code redistributed.
- **Reproduction and protected materials.** Private `cate-nie-wager-2021-c-v1.zip` contains the eight core files, `checks/report.json`, `checks/sample.json` and `MANIFEST.json`. Review the source, unpack into `contributions/cate-nie-wager-2021-c-v1/` in the student toolkit, then run `python collect.py check contributions/cate-nie-wager-2021-c-v1 --run --n 128 --seed SEED` with SEED from the private report. The recorded check passed the sole scenario under Python 3.13.5, standard library only. Full generator, config, selected settings, query, seeds, sample and check evidence available through agreed private review. No official evaluation tables generated; local check and packaging do not imply maintainer receipt or scientific acceptance.
