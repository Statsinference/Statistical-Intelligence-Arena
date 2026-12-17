# Two dependent binary mediators with a covariate-dependent Plackett odds ratio

## Research question

- **Primary domain.** `mediation`
- **Keywords.** Multiple binary mediators; Plackett copula; Mediator dependence; Natural indirect effect; Outcome interactions.
- **Question and intended use.** Estimate the total joint natural indirect effect (NIE) of a binary treatment through two dependent binary mediators. This is a source-grounded candidate with complete equations from the first author's thesis chapter corresponding to a Biometrika paper; published-version simulation details still require direct comparison.
- **Behavior under test.** Mediator dependence varies with treatment and a baseline covariate, while the outcome contains $`A\times M_1`$, $`A\times M_2`$ and $`M_1\times M_2`$ interactions. An estimator that multiplies separate marginal effects and ignores the joint mediator law can miss the interaction contribution.

## Study design and data source

- **Motivation and references.** Xia and Chan (2022), [*Decomposition, identification and multiply robust estimation of natural mediation effects with multiple mediators*](https://doi.org/10.1093/biomet/asac004), *Biometrika* 109(4), 1085–1100, DOI 10.1093/biomet/asac004. The precise simulation equations below were read in first-author Xia's [doctoral thesis](https://digital.lib.washington.edu/researchworks/bitstreams/799a140c-8c77-4ead-a5ec-85cf30ce035b/download), Chapter 4 §4.4 (PDF p.77), on the same research. The published Biometrika article/supplement has not yet been checked line by line, so this is **not yet claimed** as an exact published-version simulation. The thesis emphasizes exit indirect effects; we target total joint NIE as a declared adaptation.
- **Population and sampling.** Independent individuals, proposed 500 rows per table as in the thesis simulation. Each row contains baseline X, treatment A, binary mediators M1/M2 and continuous Y. All structural coefficients and noise laws stay fixed across tables.

## DAG and identification

- **Variables and causal structure.** X is an observed baseline common cause of A, both mediators and Y. A affects both mediators and Y. M1 and M2 both affect Y. Their residual dependence is represented by a joint conditional disturbance distribution, with no causal arrow between them. Disturbances are independent of the outcome error conditional on A,X.
- **DAG edges.** `X -> A, X -> M1, X -> M2, X -> Y, A -> M1, A -> M2, A -> Y, M1 -> Y, M2 -> Y`
- **Assumptions.** Consistency, no interference, treatment exchangeability conditional on X, no hidden mediator–outcome confounding conditional on A,X, cross-world independence for the natural joint effect, and positive treatment/mediator cell probabilities at finite X. The conditional dependence between M1/M2 is specified by the Plackett odds ratio, not by a mediator causal ordering.

## Variables and data-generating process

- **Variables and observed input.** Learners receive exactly `X,A,M1,M2,Y`, with X/Y real and A/M1/M2 binary. No joint-cell probabilities, true NIE, errors or potential outcomes appear in the table.
- **Draw order and scenarios.** One fixed thesis §4.4 scenario. Draw X, then A conditional on X, then the joint binary mediator pair conditional on A,X, then Y. Independent subjects and distinct table seeds. The paper's fitted-model misspecification cases change estimators, not this DGP.

### Structural equations

- **Structural parents.** `X -> A, X -> M1, X -> M2, X -> Y, A -> M1, A -> M2, A -> Y, M1 -> Y, M2 -> Y`

```math
\begin{aligned}
X&\sim N(0,1),\qquad P(A=1\mid X)=\mathrm{expit}(-0.6+1.2X),\\
p_1&=P(M_1=1\mid A,X)=\mathrm{expit}(-0.2-0.3A+1.5X),\\
p_2&=P(M_2=1\mid A,X)=\mathrm{expit}(-0.1-0.4A+1.2X),\\
\omega&=\mathrm{OR}(M_1,M_2\mid A,X)=\exp(1-2A+5X),\\
\frac{q_{11}(1-p_1-p_2+q_{11})}{(p_1-q_{11})(p_2-q_{11})}&=\omega,\\
Y&=1+2A+2M_1+4M_2+3X+4AM_2+2AM_1+4M_1M_2+\epsilon_Y,\\
\epsilon_Y&\sim N(0,9).
\end{aligned}
```

Here $`q_{11}=P(M_1=M_2=1\mid A,X)`$ is the unique solution on $`[\max(0,p_1+p_2-1),\min(p_1,p_2)]`$. The other three cell probabilities are $`p_1-q_{11},p_2-q_{11},1-p_1-p_2+q_{11}`$. The normal second argument 9 is **variance**. The generator solves the conditional log odds-ratio equation by bisection.

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| $`X,A`$ | Baseline and treatment | Observed `X`,`A`, laws above. |
| $`M_1,M_2`$ | Dependent binary mediators | Observed, joint conditional cell law fully specified above. |
| $`Y,\epsilon_Y`$ | Outcome and disturbance | Observed Y; independent Gaussian error variance 9. |
| $`p_1,p_2,q_{11},\omega`$ | Margins, joint cell and dependence | Functions of A,X given in equations. |
| $`\mathrm{expit}(t)`$ | Logistic function | $`1/(1+e^{-t})`$. |
| $`n`$ | Individuals per table | Proposed $`n=500`$. |

## Data-generating process and estimand

- **Estimand.** NIE. $`\theta=E\{Y(1,M_1(1),M_2(1))-Y(1,M_1(0),M_2(0))\}`$, jointly intervening on both mediators, with outcome treatment fixed at 1. Its value under the equations is approximately $`-1.1874076370242161`$ outcome units.
- **Truth check.** For fixed X, the treated-outcome conditional mean contrast is $`4[p_1(1,X)-p_1(0,X)]+8[p_2(1,X)-p_2(0,X)]+4[q_{11}(1,X)-q_{11}(0,X)]`$. Integrate this against the standard-normal X density on $`[-10,10]`$ by 4096-panel Simpson quadrature. A separate four-state outcome enumeration on an 8192-point midpoint grid agrees to less than $`2\times10^{-6}`$; grid refinement and the Gaussian tail bound are included in the private truth check. The numeric target is derived here, not quoted from the source.

## Benchmark comparison

- **Output and comparator.** Each method outputs one joint NIE estimate and, if supported, a 95% interval. Compare an estimator respecting the joint mediator distribution with a marginal-independence plug-in baseline, using the same observed table and no oracle probabilities. Mediator-specific exit effects can be secondary outputs but are not silently mixed with this joint target.
- **Scoring and replication.** Propose 200 independent 500-row tables for a later comparison. Report point-estimate bias, RMSE and failure rate; interval coverage and finite length where available. Count all attempts in failure rates and report exceptions/nonfinite outputs separately. The collection smoke check is not an interval evaluation.

## Materials and access

- **Public materials.** The Biometrika DOI and first-author thesis link identify the research and the exact version of the simulation equations used here. No PDF, author code or real data is redistributed.
- **Reproduction and protected materials.** A private ZIP contains independent generator, fixed configuration, schema, numerical truth, separate four-state verifier and passing machine checks. Scientific review must compare the thesis §4.4 equations against the published version/supplement and confirm distinctness from the existing Xia–Chan JASA design with a treatment-induced confounder.
