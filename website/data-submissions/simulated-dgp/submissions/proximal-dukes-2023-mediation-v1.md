# Proximal mediation with a latent confounder and correlated baseline covariates

## Research question

- **Primary domain.** `proximal`
- **Keywords.** Natural direct effect; Mediation; Latent confounding; Gaussian proxies; Multiple robustness
- **Question and intended use.** Can a method recover a natural direct effect when a latent variable confounds the treatment, mediator, and outcome? This teaching and benchmark candidate uses the main simulation of Dukes, Shpitser, and Tchetgen Tchetgen (2023). The target is a mediation effect, and the primary domain is proximal because identification and the intended comparisons use proxy bridges to account for the latent confounder.
- **Behavior under test.** Measured covariates and two imperfect proxies leave residual confounding if they are simply included in a conventional regression. The source's proximal mediation estimators instead use bridges to recover the mean outcome under treatment with the mediator set to its untreated potential value. The proposed comparison tests recovery of the natural direct effect and the consequences of bridge working-model misspecification.

## Study design and data source

- **Motivation and references.** [Oliver Dukes, Ilya Shpitser, and Eric J. Tchetgen Tchetgen (2023), *Proximal mediation analysis*](https://doi.org/10.1093/biomet/asad015), *Biometrika* 110(4), 973–987. The inspected [arXiv:2109.11904v2](https://arxiv.org/abs/2109.11904v2) has a version date of 30 August 2023 and a cover date of 31 August 2023. Its main simulation equations are in Section 4, PDF pp. 13–14, with results on p. 15 and additional design variants discussed on p. 16. This contribution implements the main probability law used in Experiments 1–4. The article's supplementary reporting states that code is available upon request; a public author-code version is not asserted here. The implementation independently expresses the reported equations in Python with a local NumPy PCG64 random stream.
- **Population and sampling.** A row is one independent synthetic subject. Two measured baseline covariates and one latent confounder have a specified joint Gaussian distribution. A binary treatment precedes the continuous mediator and final continuous outcome. The source comparison uses `n=2000` subjects per table and 1000 attempted replicates. All parameters are fixed across subjects and tables within the single registered scenario `original_main`; no real Job Corps observations are used.

## DAG and identification

- **Variables and causal structure.** `X1,X2` are measured baseline covariates; `U` is a latent baseline confounder. `A` is treatment, `M` is the mediator, `Z` is the exposure-inducing proxy, `W` is the outcome-inducing proxy, and `Y` is the outcome. `W` directly affects `Y` in this source law. The proxy `Z` is a descendant of `A`, but has no direct effect on `M` or `Y`. The baseline joint Gaussian law is implemented through the equivalent factorization `X1,X2` then `U|X1,X2`, represented by `X1 -> U` and `X2 -> U` below. These two arrows describe the chosen sampling representation of the reported baseline joint law; the paper does not identify a substantive causal direction among baseline variables. Both the intervention target and this contribution's scope concern interventions on `A` and `M`, rather than interventions on the baseline variables.
- **DAG edges.** `X1 -> U, X2 -> U, X1 -> A, X2 -> A, U -> A, A -> Z, X1 -> Z, X2 -> Z, U -> Z, X1 -> W, X2 -> W, U -> W, A -> M, X1 -> M, X2 -> M, U -> M, A -> Y, M -> Y, W -> Y, X1 -> Y, X2 -> Y, U -> Y`
- **Assumptions.** Subjects are independent, consistency holds for treatment and mediator interventions, and there is no interference. Conditional on `(U,X1,X2)`, the independent structural disturbances supply latent treatment and mediator exchangeability and the cross-world independence used by the natural-effect definition. The exposure proxy has no direct mediator or outcome effect; the outcome proxy is unaffected by treatment or exposure-proxy interventions and does not cause the mediator. Logistic treatment probabilities lie strictly between zero and one at each finite history, and the Gaussian mediator has positive density on the real line. The unbounded baseline law does not give a uniform global overlap bound. Proximal identification also invokes the source's completeness and bridge-existence conditions. Nonzero latent loadings in `Z` and `W`, nondegenerate Gaussian residual variation, and the explicit bridge identities below describe the intended proxy mechanism; numerical checks alone are not a general proof of completeness.

## Variables and data-generating process

- **Variables and observed input.** Estimators receive exactly seven columns in this order: `X1,X2,A,Z,W,M,Y`. Treatment is binary; all other observed columns are real valued in arbitrary synthetic units. `U` is internal to the generator and is never exported. Counterfactual mediator or outcome values, reference values, and oracle bridge evaluations are also excluded from the observed table. The four measured covariate/proxy columns are `X1,X2,Z,W`; the post-treatment mediator is additionally supplied as part of the mediation task.
- **Draw order and scenarios.** For each subject draw independent standardized Gaussian disturbances for the two measured baseline variables, the residual latent confounder, the proxies, mediator, and outcome. Generate `X1,X2,U,A,Z,W,M,Y` in that order. The treatment randomization disturbance is independent of all Gaussian disturbances. There is one registered DGP scenario, `original_main`. Source Experiments 1–4 retain this same law and change nuisance working models; they are not four DGP mechanisms. The source's additional Experiments 5–9 change assumptions or proxy strength and are not registered in this package.

### Structural equations

- **Structural parents.** `X1 -> U, X2 -> U, X1 -> A, X2 -> A, U -> A, A -> Z, X1 -> Z, X2 -> Z, U -> Z, X1 -> W, X2 -> W, U -> W, A -> M, X1 -> M, X2 -> M, U -> M, A -> Y, M -> Y, W -> Y, X1 -> Y, X2 -> Y, U -> Y`

For each subject `i=1,...,n`, suppress the subject index and define

```math
\epsilon_1,\epsilon_2,\epsilon_U,\epsilon_Z,\epsilon_W,\epsilon_M,\epsilon_Y
\mathrel{\overset{\mathrm{ind}}\sim}N(0,1),
\qquad \operatorname{expit}(s)=\frac{1}{1+\exp(-s)}.
```

An equivalent sequential representation of the source's joint baseline law is

```math
X1=0.25+0.5\epsilon_1,\qquad X2=0.25+0.5\epsilon_2,
\qquad U=0.2(X1-0.25)+0.2(X2-0.25)+\sqrt{0.98}\epsilon_U.
```

It gives exactly the source distribution

```math
\begin{pmatrix}X1\\X2\\U\end{pmatrix}
\sim N\!\left[
\begin{pmatrix}0.25\\0.25\\0\end{pmatrix},
\Sigma=\begin{pmatrix}0.25&0&0.05\\0&0.25&0.05\\0.05&0.05&1\end{pmatrix}
\right].
```

The remaining sampling laws are

```math
p(X1,X2,U)=\operatorname{expit}(-0.5X1-0.5X2-0.4U),
\qquad A\mid X1,X2,U\sim\operatorname{Bernoulli}\{p(X1,X2,U)\},
```

```math
Z=0.2-0.52A+0.2(X1+X2)-U+\epsilon_Z,
```

```math
W=0.3+0.2(X1+X2)-0.6U+\epsilon_W,
```

```math
M=-0.3A-0.5(X1+X2)+0.4U+\epsilon_M,
```

```math
Y=2+2A+M+2W-X1-X2-U+2\epsilon_Y.
```

The Bernoulli draw uses its own disturbance independently of the displayed Gaussian disturbances. For counterfactuals, keep the baseline values and disturbances fixed. Replace the mediator equation's treatment by `a'` to define `M(a')`, then replace the outcome equation's treatment and mediator by `a` and `M(a')`. Since `W` is unaffected by treatment, it retains the same value across these interventions. The treatment-dependent `Z` is not an argument of the mediator or outcome equations.

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| `i,n` | Sampling index and table size | `i=1,...,n` independent subjects; source comparison `n=2000`; local smoke tables use `n=128`. |
| `X1,X2` | Measured baseline covariates | Independent `N(0.25,0.25)` variables in the sequential representation; observed. |
| `U,Sigma` | Latent baseline confounder and joint covariance | `E[U]=0`, `Var(U)=1`, `Cov(X1,U)=Cov(X2,U)=0.05`; full matrix displayed above; `U` is internal. |
| `epsilon_1,epsilon_2,epsilon_U` | Standardized baseline disturbances | Independent `N(0,1)` draws for each subject; coefficients `0.5,0.5,sqrt(0.98)` give the exact baseline covariance. |
| `A,p,expit,s` | Treatment, its propensity, and logistic link | Binary `A`; `p=expit(-0.5X1-0.5X2-0.4U)`; `s` is a real logistic argument; no intercept in the source treatment logit. |
| `Z` | Exposure-inducing proxy | Intercept `0.2`; coefficients `-0.52,0.2,0.2,-1` on `(A,X1,X2,U)`; residual standard deviation `1`; observed. |
| `W` | Outcome-inducing proxy | Intercept `0.3`; coefficients `0.2,0.2,-0.6` on `(X1,X2,U)`; residual standard deviation `1`; observed and a direct outcome parent. |
| `M` | Continuous mediator | Coefficients `-0.3,-0.5,-0.5,0.4` on `(A,X1,X2,U)`; zero intercept and residual standard deviation `1`; observed. |
| `Y` | Continuous outcome | Intercept `2`; coefficients `2,1,2,-1,-1,-1` on `(A,M,W,X1,X2,U)`; residual standard deviation `2`; observed. |
| `epsilon_Z,epsilon_W,epsilon_M,epsilon_Y` | Standardized downstream disturbances | Independent `N(0,1)` at subject level, independent of the baseline and treatment randomization disturbances; outcome disturbance is multiplied by `2`. |
| `a,a',M(a'),Y(a,m)` | Interventions and counterfactuals | `a,a'` belong to `{0,1}`; use the same baseline and exogenous disturbances in the displayed structural system, replacing the relevant treatment and mediator equations. |
| `mu(a,a')` | Nested population mean | `E[Y{a,M(a')}]=2.05+2a-0.3a'`; hence `mu(0,0)=2.05`, `mu(1,0)=4.05`, `mu(1,1)=3.75`, and `mu(0,1)=1.75`. |
| `psi,delta,theta` | Mediation functional, untreated mean, and NDE | `psi=mu(1,0)=4.05`; `delta=mu(0,0)=2.05`; primary `theta=psi-delta=2`. |
| `S,h1,h0,hdelta` | Covariate sum and outcome bridges | `S=X1+X2`; fixed locally derived functions displayed in the truth check; their inputs are observed proxies, covariates, and mediator. |
| `r(Xj)` | Comparator working-model transform | `r(Xj)=abs(Xj)^(1/2)` for `j=1,2`; used in misspecified bridges instead of `Xj`; it does not alter a generated table. |
| `seed` | Local random-stream identifier | Passed to `Generator(PCG64(seed))` for each table; smoke seed `1729`; further diagnostic seeds and draw sizes are in `config.json` and the check report. |

## Data-generating process and estimand

- **Estimand.** Natural direct effect (NDE). The scalar target is $\theta=E[Y\{1,M(0)\}]-E[Y\{0,M(0)\}]=\psi-\delta=2$ in outcome units, over the synthetic baseline population. It holds the mediator to the value it would take under no treatment while changing treatment from zero to one. This preserves the target used by the source's main simulation comparison. The mediation functional $\psi=4.05$ is an intermediate mean; the natural indirect effect $E[Y\{1,M(1)\}]-E[Y\{1,M(0)\}]=-0.3$ and total effect $1.7$ are supplementary explanatory quantities, rather than the scalar returned by the interface.
- **Truth check.** The baseline means give $E[X1+X2]=0.5$, $E[U]=0$, $E[W]=0.4$, and $E[M(a')]=-0.3a'-0.25$. Thus $\mu(a,a')=2+2a+(-0.3a'-0.25)+2(0.4)-0.5=2.05+2a-0.3a'$. The included truth routine propagates configured structural means with exact rational arithmetic on the decimal coefficients and reports the final floating-point conversion error. No estimated Monte Carlo truth is needed for the target `2`.

An independent local derivation uses the recursive outcome bridges

```math
S=X1+X2,\qquad
h_1(W,M,X)=\frac{7}{2}+\frac{11}{3}W+M-\frac{4}{3}S,
```

```math
h_0(W,X)=\frac{37}{10}+3W-\frac{17}{10}S,
\qquad h_\delta(W,X)=\frac{17}{10}+3W-\frac{17}{10}S.
```

The conditional expectation of `h1` over `W` equals the outcome conditional mean at `A=1`, given `(U,M,X)`. Integrating over the untreated mediator gives `4.6-1.1S-1.8U`, also the conditional mean of `h0` given `(U,X)`. The untreated outcome conditional mean is `2.6-1.1S-1.8U`, matched by `hdelta`. Consequently `E[h0]=4.05`, `E[hdelta]=2.05`, and their difference is `2`. These numerical bridge coefficients are derived for this contribution; they are not represented as numerical coefficients printed in the article. The independent verifier checks the bridge coefficient identities, the nested mean calculation, generator fidelity, baseline covariance, treatment assignment, and fixed-seed counterfactual diagnostics. Finite simulations diagnose implementation behavior; their uncertainty does not replace the exact truth routine's error bound.

## Benchmark comparison

- **Output and comparator.** Each estimator should return a point estimate of `theta`, its standard error, and a 95% confidence interval using the same seven observed columns. Follow the source's proximal outcome-regression, hybrid, inverse-probability-weighted, and multiply robust mediation estimators (P-OR, P-hybrid, P-IPW, and P-MR), subtracting a common proximal doubly robust estimate of `delta` as specified in the paper. A conventional OLS comparator regresses `Y` on `A,M` and the measured covariate/proxy set and uses the coefficient of `A` as its direct-effect estimate. It receives the same observed table and assumes sufficient adjustment using measured variables.
- **Scoring and replication.** The source-compatible plan uses 1000 attempted tables of `n=2000`. Compare four source working-model settings: all bridges correct; `q0,q1` misspecified; `q1,h0` misspecified; and `h1,h0` misspecified. Misspecification replaces the corresponding bridge's `X1,X2` inputs by `abs(X1)^(1/2),abs(X2)^(1/2)`. These are estimator configurations applied to shared tables from the same DGP. Report each method and configuration separately, with bias, MSE or RMSE, empirical standard deviation, average estimated standard error, 95% coverage, interval length, and failure counts. State valid and attempted denominators for point and interval metrics; additionally report attempted-run coverage with failed intervals counted as noncoverage. No aggregate score is needed; any later aggregate must predeclare its weights. The full estimator performance and coverage comparison is planned, not executed in this local contribution.

## Materials and access

- **Public materials.** The DOI and immutable arXiv version identify the source. The arXiv v2 record links to a [Creative Commons Attribution 4.0 license](https://creativecommons.org/licenses/by/4.0/). The package contains an independent Python expression of the reported probability laws and original documentation. It does not redistribute the article PDF, author code, or the Job Corps data. The article's statement that code is available upon request is not treated as a public code license or a verified code release; rights in external code and other linked materials must be assessed separately from the preprint's license.
- **Reproduction and protected materials.** The contribution folder and matching ZIP include `collection.json`, `config.json`, `generator.py`, `truth.py`, `verify.py`, `schema.csv`, `requirements.txt`, `card.md`, and the local check artifacts. From the task directory run `python -B DGP_学生参考包/collect.py check DGP/P3/proximal-dukes-2023-mediation-v1 --run --n 128 --seed 1729`. Local verification uses Python `3.12.14` and NumPy `2.3.5`, pinned in the dependency record. The exact parameters, seeds, and reference calculations are included; no protected or external dataset is needed. Actual check results and hashes are recorded in `checks/report.json`. AI assistance was used to inspect source equations, derive bridge and truth identities, and draft the implementation and documentation; scientific review remains separate from the technical checks. This deliverable is generated locally without a GitHub push, pull request, or submission.
