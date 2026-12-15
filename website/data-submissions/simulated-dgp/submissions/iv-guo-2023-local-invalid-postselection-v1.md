# Locally invalid instruments and post-selection inference

## Research question

- **Primary domain.** `iv`
- **Keywords.** Invalid instruments; Plurality identification; Local invalidity; Post-selection inference.
- **Question and intended use.** Estimate a continuous-treatment causal slope with only two valid instruments among six relevant candidates. Nearby invalidity ratios make valid-set selection unstable in finite samples.
- **Behavior under test.** An all-IV 2SLS fit is biased, and a majority-valid method assumes a false majority. Searching and sampling confidence intervals account for uncertain valid-set selection.

## Study design and data source

- **Motivation and references.** Zijian Guo (2023), [*Causal inference with invalid instruments: post-selection problems and a solution using searching and sampling*](https://doi.org/10.1093/jrsssb/qkad049), *JRSS-B*, §7 setting S5 and equations (1)--(2). The [author's public replication repository](https://github.com/zijguo/Searching-Sampling-Replication) `simulations/homo_case.R` specifies $`\beta=1`$, intercepts and numerical coefficients. Downloaded R file SHA-256: `1e1007116e11ad398d875d3cf51ceff4292955e64851d99ddd7e81f35ec63a61`.
- **Status and provenance.** This packet follows **the paper's §7 S5 direct-effect order** at $`\tau=0.4`$: $`(0,0,-0.8,-0.4,0.2,0.3)`$. The public `homo_case.R` instead orders them $`(0,0,0.2,-0.8,-0.4,0.3)`$; this packet does not claim to reproduce that R run. The paper's general model calls the first $`X`$ an intercept, but §7 samples all ten $`X`$ jointly as Gaussian. We follow the explicit §7 Gaussian design and use the author's separate intercepts $`0.5,-0.5`$. The latter convention remains a documented adaptation for review.
- **Family scope.** One S5 local-invalidity family; changes in sample size and seed do not create additional mechanisms.
- **Population and sampling.** Independent individuals with six correlated Gaussian candidate instruments, ten correlated Gaussian covariates, continuous treatment/outcome and two hidden correlated errors.

## DAG and identification

- **Variables and causal structure.** All six $`Z_j`$ predict treatment, but only $`Z_1,Z_2`$ have no direct outcome effect. Correlated treatment/outcome errors make treatment endogenous. Observed covariates affect both treatment and outcome.
- **DAG edges.** `Z -> D, Z3 -> Y, Z4 -> Y, Z5 -> Y, Z6 -> Y, X -> D, X -> Y, E_D -> D, E_D -> Y, D -> Y`
- **Assumptions.** Constant additive effect, independent instrument/error roots, nonzero first stages and exclusion for $`Z_1,Z_2`$ only. Two zero-invalidity ratios form the largest exact ratio cluster, so the population plurality rule holds; the majority rule fails.

## Variables and data-generating process

- **Observed input.** $`Z_1,\ldots,Z_6,X_1,\ldots,X_{10},D,Y`$. Structural errors and validity labels are hidden.
- **Draw order.** Draw the 16-dimensional Gaussian row with AR(1) covariance and independent correlated structural errors, then calculate treatment and outcome.

### Structural equations

- **Structural parents.** `Z -> D, Z3 -> Y, Z4 -> Y, Z5 -> Y, Z6 -> Y, X -> D, X -> Y, E_D -> D, E_D -> Y, D -> Y`

```math
\begin{aligned}
W&=(Z_1,\ldots,Z_6,X_1,\ldots,X_{10})\sim N_{16}(0,\Sigma),\quad\Sigma_{jk}=0.5^{|j-k|},\\
(e_D,e_Y)&\sim N_2\!\left(0,\begin{bmatrix}1&0.8\\0.8&1\end{bmatrix}\right),\quad W\perp(e_D,e_Y),\\
\gamma&=0.5\mathbf 1_6,\quad\alpha=(0,0,-0.8,-0.4,0.2,0.3),\\
\psi&=(1.1,1.2,\ldots,2.0),\quad\phi=(0.6,0.7,\ldots,1.5),\\
D&=0.5+Z^\top\gamma+X^\top\psi+e_D,\\
Y&=-0.5+D+Z^\top\alpha+X^\top\phi+e_Y.
\end{aligned}
```

The paper's §7 sets $`\gamma_0=0.5`$ and $`\tau=0.4`$, so $`\tau\gamma_0=0.2`$ and $`\tau\gamma_0+0.1=0.3`$. The author's R code orders the four nonzero entries differently. The AR(1) Gaussian distribution is sampled recursively using $`W_1\sim N(0,1)`$ and $`W_j=0.5W_{j-1}+\sqrt{0.75}\eta_j`$.

| Symbol | Meaning | Setting |
| --- | --- | --- |
| $`Z_1,\ldots,Z_6`$ | Candidate instruments | All relevant, only first two valid. |
| $`X_1,\ldots,X_{10}`$ | Observed covariates | Jointly Gaussian. |
| $`e_D,e_Y`$ | Hidden errors | Unit variances, correlation 0.8. |
| $`\alpha`$ | Direct outcome effects | Four nonzero entries. |
| $`\theta`$ | Unit-change effect | 1. |

## Data-generating process and estimand

- **Estimand.** $`\theta=E\{Y(d+1)-Y(d)\}=1`$. This is the causal structural slope, not the all-IV regression slope.
- **Truth check.** Holding $`Z,X,e_Y`$ fixed, a one-unit treatment intervention changes $`Y`$ by one. The reduced-form ratios $`1+\alpha_j/0.5`$ have two exact valid ratios and four distinct invalid ratios, including nearby values 1.4 and 1.6.

## Benchmark comparison

- **Output and comparator.** Estimate the slope and, where supported, a 95% interval using searching/sampling methods versus all-IV 2SLS and majority-valid selection. All methods see the same observed table without oracle validity labels.
- **Scoring and replication.** Compare bias, RMSE, interval coverage, width and failure rates over fresh tables. The source emphasizes coverage after uncertain IV selection.

## Materials and access

- **Public materials.** Journal DOI, author manuscript and linked public R code; R code is not redistributed in the ZIP.
- **Reproduction and protected materials.** Independent standard-library generator. Scientific review should assess the paper/code coefficient difference, the explicit separate-intercept adaptation, and this S5 law's independence from the existing Kang/Guo linear invalid-IV proposal.
