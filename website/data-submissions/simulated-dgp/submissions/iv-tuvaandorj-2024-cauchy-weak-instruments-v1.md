# Weak instruments with independent Cauchy roots

## Research question

- **Primary domain.** `iv`
- **Keywords.** Weak instruments; Cauchy errors; Infinite moments; Permutation Anderson–Rubin inference.
- **Question and intended use.** Test a scalar structural IV coefficient under weak instrument scaling and independent heavy-tailed roots.
- **Behavior under test.** Ordinary Gaussian or finite-variance asymptotics may fail even though instruments are independent of the structural error. This case assesses permutation and rank-based inference for the structural coefficient.

## Study design and data source

- **Motivation and references.** Purevdorj Tuvaandorj (2024), [*Robust Permutation Tests in Linear Instrumental Variables Regression*](https://doi.org/10.1080/01621459.2024.2412363), *JASA*. [Author manuscript](https://arxiv.org/abs/2111.13774), v5 PDF §3 and §3.1, physical pp.18–20. The PDF is an accepted-manuscript version dated October 2024, while arXiv v5 was posted in November 2026; final-version equivalence requires review. This packet selects the paper's p=1, k=5, n=100, nominal λ=4, ρ=.5 heavy-tail case. The source compares tests, not causal ATE estimates.

**Status and provenance.** Candidate for scientific review (`awaiting_scientific_review`), not accepted benchmark data. One fixed source scenario; different seeds and table counts are replications. The finite-variance concentration-parameter interpretation of λ does not apply to Cauchy W: here λ=4 indexes the source coefficient scaling only.

**Family scope.** A heavy-tailed, weak-IV linear mechanism, distinct from invalid-exclusion and binary-complier families. Compare again against new PR comments before submission.

- **Population and sampling.** Each row is an independent subject. The source uses n=50 or 100 and k=5 or 10 in §3.1; this packet fixes n=100 and k=5. The generation API allows other smoke-check n, but that does not make a new mechanism.

## DAG and identification

- **Variables and causal structure.** W1–W5 are independent candidate IVs. The structural error U affects both treatment A through V and outcome Y directly. E is an independent Cauchy root entering V. There are no observed covariates at p=1.
- **DAG edges.** `W1 -> A, W2 -> A, W3 -> A, W4 -> A, W5 -> A, U -> A, U -> Y, E -> A, A -> Y`
- **Assumptions.** Consistency and no interference; W is independent of U and E. Exclusion holds. The paper's permutation test uses instrument–error independence, stronger than mere zero covariance; covariance is undefined here. The structural coefficient is defined by the equation, but population means and hence an ATE expressed as a difference of expected outcomes need not exist. Instrument strength is small by source coefficient scaling.

## Variables and data-generating process

- **Variables and observed input.** Five continuous W columns, continuous endogenous A and outcome Y. U and E are hidden. Only W1–W5,A,Y are exported.
- **Draw order and scenarios.** Independently draw W1–W5,U,E from standard Cauchy distributions. Form V, then A, then Y. All coefficients are fixed before sampling; no per-table redraw. This is the §3.1 p=1 case with all nuisance intercepts zero.

### Structural equations

- **Structural parents.** `W1 -> A, W2 -> A, W3 -> A, W4 -> A, W5 -> A, U -> A, U -> Y, E -> A, A -> Y`

```math
W_j,U,E\overset{\mathrm{ind}}{\sim}\mathrm{Cauchy}(0,1),\quad j=1,\ldots,5,
\qquad \theta=0,\quad\rho=0.5,\quad n_0=100,\quad k=5,\quad\lambda=4.
```

```math
\Gamma_j=\sqrt{\lambda/(n_0k)}=\sqrt{4/500},\quad
V=\rho U+\sqrt{1-\rho^2}\,E,\quad
A=\sum_{j=1}^{5}\Gamma_j W_j+V,\quad
Y=\theta A+U.
```

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| $`W_1,\ldots,W_5`$ | Observed candidate IVs | Independent standard Cauchy; each affects A, not Y directly. |
| $`U,E,V`$ | Hidden structural errors | U and E independent standard Cauchy; V combines them and is dependent on U. |
| $`A,Y`$ | Treatment and outcome | Continuous observed columns. |
| $`\Gamma_j,n_0,k,\lambda,\rho`$ | Source coefficient settings | All five Γ entries equal sqrt(4/(100·5)); λ is only a scale label under infinite variance. |
| $`\theta`$ | Target | Scalar structural coefficient 0; not an expected causal contrast. |

## Data-generating process and estimand

- **Estimand.** The coefficient $`\theta=0`$ in the structural equation $`Y=\theta A+U`$. It is the null value tested in source §3. It is not an ATE: Cauchy U has no finite mean.
- **Truth check.** For a fixed W,U,E, structural substitution of A=a and A=a+1 gives a unit contrast of θ in Y, but no population expectation is taken. An independent verifier checks the algebraic contrast, Γ scaling and the zero direct W-to-Y path. Quantiles of generated errors can be smoke-tested without treating sample moments as truth.

## Benchmark comparison

- **Output and comparator.** A confidence set or level-α test for θ=0; compare the paper's permutation Anderson–Rubin test with conventional heteroskedasticity-robust AR and rank-based AR tests. Do not score this as an ATE estimator.
- **Scoring and replication.** Source §3.1 uses 2,000 replications and 999 permutation samples per replication. These are proposed future evaluation settings; no estimator, permutation test or coverage experiment has been run here. Count failed/nonfinite runs separately. The local 128-row check tests data generation only.

## Materials and access

- **Public materials.** DOI and author manuscript above. Paper and author code are not redistributed.
- **Reproduction and protected materials.** Independently written local ZIP includes source settings, generator, schema, analytic truth and verifier. The generator clips uniform random draws strictly away from 0 and 1 before the inverse Cauchy transform to return finite machine values; this numerical clipping is an implementation adaptation, not a source model change. Scientific review must check journal-version correspondence and whether the project's IV target policy accepts a structural coefficient without finite ATE.
