# Invalid instruments with a saturated interaction first stage

## Research question

- **Primary domain.** `iv`
- **Keywords.** Invalid instruments; Multiple binary instruments; Nonlinear first stage; G-estimation; Constant causal effect.
- **Question and intended use.** Estimate the constant additive causal effect of a continuous treatment when three of five candidate instruments directly affect the outcome.
- **Behavior under test.** An all-instruments 2SLS analysis violates exclusion. The first stage contains every nonempty interaction among five binary instruments, while the outcome and treatment errors are correlated.

## Study design and data source

- **Motivation and references.** Sun, Liu and Tchetgen Tchetgen (2023), [*Semiparametric efficient G-estimation with invalid instrumental variables*](https://doi.org/10.1093/biomet/asad011), *Biometrika*. The [author manuscript](https://arxiv.org/abs/2110.10615), §4.1 (arXiv v4 PDF p. 14), specifies the five Bernoulli instruments, saturated first stage, error covariance, coefficient grids and invalid-instrument patterns. This packet fixes the source's β=1, C=0.6, π=(0,0,0.2,0.2,0.2) case. The published simulation has not been checked line by line.
- **Population and sampling.** Independent subjects; proposed n=10,000 per table as in source §4.1. Observed columns are Z1,...,Z5,A,Y. All structural disturbances and the true beta are withheld from estimators.

## DAG and identification

- **Variables and causal structure.** Z1-Z5 are independent binary candidate instruments. Each affects treatment A through main and interaction terms. Z3-Z5 also directly affect Y, violating exclusion. Correlated hidden structural disturbances cause A-Y endogeneity.
- **DAG edges.** `Z1 -> A, Z2 -> A, Z3 -> A, Z4 -> A, Z5 -> A, Z3 -> Y, Z4 -> Y, Z5 -> Y, A -> Y, U -> A, U -> Y`
- **Assumptions.** Consistency and no interference. All Z variables are independent of the joint structural errors. Three candidate instruments deliberately violate exclusion, so ordinary all-valid IV identification is inapplicable. The source's G-estimation strategy uses its stated interaction/rank conditions; the synthetic structural law independently defines the causal truth. The common error factor U in the DAG denotes the dependence between the two structural errors.

## Variables and data-generating process

- **Variables and observed input.** Five binary Z columns, continuous A and Y. For each subject, generate Z and independent Gaussian roots G1,G2, form correlated errors, then A and Y.
- **Draw order and scenarios.** One fixed source scenario; changing n or seed only replicates the same DGP. Source comparisons with other π patterns are not counted here.

### Structural equations

- **Structural parents.** `Z1 -> A, Z2 -> A, Z3 -> A, Z4 -> A, Z5 -> A, Z3 -> Y, Z4 -> Y, Z5 -> Y, A -> Y, U -> A, U -> Y`

```math
Z_k\overset{\mathrm{ind}}\sim\mathrm{Bernoulli}(0.8),\quad k=1,\ldots,5,\qquad
G_1,G_2\overset{\mathrm{iid}}\sim N(0,1).
```

```math
\epsilon_2=G_2,\qquad \epsilon_1=0.25G_2+\sqrt{1-0.25^2}\,G_1,\qquad
\mathrm{Cov}(\epsilon_1,\epsilon_2)=0.25.
```

```math
f(Z)=\sum_{\varnothing\ne S\subseteq\{1,\ldots,5\}}\prod_{k\in S}Z_k
=\prod_{k=1}^{5}(1+Z_k)-1,\quad
A=0.6f(Z)+\epsilon_2,\quad
Y=A+0.2(Z_3+Z_4+Z_5)+\epsilon_1.
```

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| $`i,n`$ | Subject, table size | iid subjects; proposed n=10,000; smoke checks may use smaller n. |
| $`Z_1,\ldots,Z_5`$ | Candidate IVs | Independent Bernoulli(0.8); Z3-Z5 have direct outcome paths. |
| $`f(Z)`$ | Saturated first-stage function | Sum of all 31 nonempty subset interaction products; product identity is exact for binary Z. |
| $`G_1,G_2`$ | Independent roots | Each standard normal. |
| $`\epsilon_1,\epsilon_2`$ | Structural errors | Joint standard normal with covariance 0.25. |
| $`A,Y`$ | Treatment, outcome | Continuous observed columns, equations above. |
| $`\beta,C,\pi`$ | Fixed parameters | β=1, C=0.6, π=(0,0,0.2,0.2,0.2); no per-table redraw. |

## Data-generating process and estimand

- **Estimand.** Constant causal effect. $`\beta=E\{Y(a+1)-Y(a)\}=1`$ outcome unit for any treatment level a, with Z and the outcome disturbance fixed under the intervention. This is a structural treatment effect, not a LATE or an all-IV 2SLS coefficient.
- **Truth check.** Substitute a and a+1 into $`Y(a)=a+0.2(Z_3+Z_4+Z_5)+\epsilon_1`$. The contrast equals 1 for every unit. An independent verifier checks this paired contrast, the 31-term product identity, and the error covariance construction.

## Benchmark comparison

- **Output and comparator.** Scalar β estimate and, where supported, a 95% interval. Compare the source's G-estimator against naive all-instruments 2SLS and a declared valid-instrument oracle; the oracle's access to validity labels is only for benchmarking.
- **Scoring and replication.** Propose 200 independent 10,000-row tables; report bias, RMSE, 95% coverage and interval length, plus failure rates across all attempts. No estimator comparison has yet been run.

## Materials and access

- **Public materials.** Journal DOI and author arXiv manuscript above. No source PDF or author code is redistributed.
- **Reproduction and protected materials.** Independently written private ZIP includes generator, config, schema, analytic truth and verifier. Reviewer must check the published-version correspondence and compare the full DGP against existing invalid-IV proposals.
