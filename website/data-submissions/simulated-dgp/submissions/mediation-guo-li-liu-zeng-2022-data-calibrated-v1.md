# Data-calibrated mediation with 1008 mediators and baseline covariates

## Research question

- **Primary domain.** mediation
- **Keywords.** High-dimensional mediation; Data-calibrated coefficients; Baseline covariates; AR(1) mediator noise; Natural indirect effect.
- **Question and intended use.** Estimate the joint natural indirect effect (NIE) of a one-unit increase in continuous trauma exposure X through 1008 methylation mediators while adjusting for observed baseline covariates S.
- **Behavior under test.** Only 11 mediator-to-outcome coefficients are nonzero, but the exposure-to-mediator paths and baseline adjustment use author-fitted coefficients. The source's nonzero path setting has a negative joint NIE despite mixed-sign individual pathways.

## Study design and data source

- **Motivation and references.** Guo, Li, Liu and Zeng (2022), [*High-Dimensional Mediation Analysis for Selecting DNA Methylation Loci Mediating Childhood Trauma and Cortisol Stress Reactivity*](https://doi.org/10.1080/01621459.2022.2053136), JASA, §4.2; [public author supplement](https://figshare.com/articles/dataset/19357300), `Simulation_confounders.R` and `results/simulation_allS.Rdata`. The script scales the first row of fitted Gamma by c1 and **overwrites** the 11 active alpha0 values before simulating. This packet freezes the source's displayed nonzero case c1=0.8, c2=0.5. The author study holds 85 real-data X,S rows fixed; this packet instead samples synthetic baseline rows from aggregate means/covariances and thresholds sex to binary. No participant-level rows are included. This is a declared distributional adaptation, not exact replay of the author's empirical covariates.
- **Population and sampling.** Independent synthetic individuals. Proposed evaluation uses n=85 per table to match the source row count. The local student collector check used n=128; coefficients and aggregate baseline moments remain fixed across tables.

## DAG and identification

- **Variables and causal structure.** Baseline S and exposure X are jointly distributed before mediator/outcome generation. S predicts M and Y, and is held fixed under the exposure intervention. X causes M and Y; M causes Y. Mediator innovations are correlated across coordinates within an individual but independent of baseline and outcome innovations. The joint baseline distribution is modeled without treating X as a cause of S.
- **DAG edges.** `S -> X, S -> M, S -> Y, X -> M, X -> Y, M -> Y`
- **Edge scope.** S denotes nine columns including intercept, age, sex and six cell-composition measurements. The intercept is a design column, not a stochastic causal parent. The displayed S→X edge describes possible baseline dependence, not an extra fitted structural equation from the paper.
- **Assumptions.** Consistency, no interference, independent subjects, fixed baseline S under intervention on X, conditional exchangeability given S in the adapted structural model, independent mediator/outcome innovations, and positivity on the continuous exposure support.

## Variables and data-generating process

- **Variables and observed input.** Each row has X, nine S columns, M_1 through M_1008, and Y: 1019 observed columns. Coefficients, innovations and truth are not exported. Sex is binary; the other non-intercept baseline columns are continuous.
- **Draw order and scenarios.** Draw the nine-coordinate vector (X,S excluding intercept) from a Gaussian with means and covariance calculated from the author's public supplementary RData, threshold sex at 0.5, and set intercept=1. Then draw AR(1) mediator noise, form M, and draw Y. These aggregate moments were derived for this packet, rather than published as a standalone table. This synthetic baseline approximates, rather than reproduces, the author's fixed participant rows.

### Structural equations

- **Structural parents.** `S -> X, S -> M, S -> Y, X -> M, X -> Y, M -> Y`

Let W be X followed by the nine S design columns. The source's fitted 10×1008 coefficient matrix Gamma, outcome vector alpha0, covariate vector alpha2 and outcome residual scale sigma1 are frozen in the private config. Replace the first row of Gamma by c1 times that row, with c1=0.8, and set c2=0.5. Generate

```math
\begin{aligned}
M&=W\Gamma+\epsilon_M,\\
Y&=M\alpha_0+c_2X+S\alpha_2+\epsilon_Y.
\end{aligned}
```

where the 1008-dimensional epsilon_M is Gaussian AR(1) with unit marginal variance and correlation 0.5 between adjacent coordinates, and epsilon_Y is independent N(0,sigma1²) with sigma1≈0.5334642. The 11 active alpha0 values, in the source script's nonzero-index order, are `(1,.9,.8,-.9,-.8,-.7,.6,.5,.4,.3,.2)`.

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| X | Observed continuous exposure | Joint synthetic baseline draw; intervention shift is +1 at fixed S. |
| S | Nine observed baseline design columns | Intercept, age, sex and six cell-composition values. |
| M | 1008 observed continuous mediators | Fitted conditional mean plus AR(1) noise. |
| Y | Observed continuous outcome | Sparse mediator and direct/covariate terms plus Gaussian error. |
| Gamma, alpha0, alpha2 | Frozen source-derived coefficients | Derived from the public author supplement, with script's alpha0 override applied. |

## Data-generating process and estimand

- **Estimand.** `NIE(1,0)=E[Y(1,M(1))-Y(1,M(0))]`, holding S fixed. Linear substitution gives `c1 * Gamma_X * alpha0 = −1.2782100285` outcome units. The natural direct effect is c2=0.5. The synthetic baseline approximation changes the covariate distribution but not this constant path-product truth.
- **Truth check.** The R audit script first reproduced the author-supplement coefficient override; the original RData alpha0 would incorrectly give −0.3860878 at c1=1. The correct overwritten coefficients give −1.2782100285 at c1=.8. A separate matrix counterfactual substitution reproduces the same NIE. The student collector's 128-row replay, schema, truth and verifier checks pass.

## Benchmark comparison

- **Output and comparator.** Request a joint NIE point estimate and 95% interval where supported. Compare high-dimensional mediation procedures with an oracle-support regression that knows the 11 active outcome mediators but receives the same observed table. This design differs from the merged Zhou–Wang–Zhao (2020) sparse-precision proposal: it has 1008 instead of 500 mediators, observed S entering M/Y, author-fitted dense Gamma, and AR(1) mediator covariance rather than sparse-precision blocks. The science reviewer must decide whether these distinctions warrant a separate mechanism.
- **Scoring and replication.** Propose 200 independent n=85 tables, reporting bias, RMSE, interval coverage/length where available and failures with the attempted-table denominator. These are proposed evaluations, not completed results.

## Materials and access

- **Public materials.** Paper DOI and public author supplement linked above; original participant-level records are not included here.
- **Reproduction and protected materials.** Private candidate ZIP `mediation-guo-li-liu-zeng-2022-data-calibrated-v1.zip` contains derived coefficients, aggregate baseline moments, independently written generator, truth, verifier and successful collector smoke report. It stays outside GitHub. Scientific source fidelity, rights and mechanism distinctness remain pending.
