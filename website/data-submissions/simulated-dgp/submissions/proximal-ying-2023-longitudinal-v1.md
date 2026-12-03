# Two-period proximal causal inference with time-varying latent confounding

## Research question

- **Primary domain.** `proximal`
- **Keywords.** Longitudinal treatment; Time-varying latent confounding; Sequential proxies; Marginal structural mean model; Double robustness
- **Question and intended use.** Can a method estimate the population effect of an additional treated period when treatment and unmeasured confounding evolve over two occasions? This teaching and benchmark candidate uses the main simulation mechanism of Ying et al. (2023). Estimators receive each subject's observed two-period history and a continuous outcome, without either latent confounder.
- **Behavior under test.** Prior treatment affects the next observed and latent covariates, which then affect subsequent treatment and the outcome. The design tests whether sequential proximal methods recover the marginal treatment effect using treatment-inducing and outcome-inducing proxy histories. The comparison also tests robustness to misspecification of the outcome or treatment bridge models. Conventional adjustment for measured history leaves confounding by the latent history.

## Study design and data source

- **Motivation and references.** [Andrew Ying, Wang Miao, Xu Shi, and Eric J. Tchetgen Tchetgen (2023), *Proximal causal inference for complex longitudinal studies*](https://doi.org/10.1093/jrsssb/qkad020), *Journal of the Royal Statistical Society Series B: Statistical Methodology* 85(3), 684–704. The locally available [arXiv:2109.07030v5](https://arxiv.org/abs/2109.07030v5), dated 3 August 2022, includes the main simulation in Supplement F.1, PDF pp. 47–49, and bridge working models (16)–(19) on PDF p. 15. The executable-law references are the authors' [data generator](https://github.com/andrewyyp/Proximal_Causal_Inference_for_Complex_Longitudinal_Studies/blob/847a1d2acacc82f36fc5d0ff49c8d08648a0c4a7/Simulation/data_generating.R) and [simulation driver](https://github.com/andrewyyp/Proximal_Causal_Inference_for_Complex_Longitudinal_Studies/blob/847a1d2acacc82f36fc5d0ff49c8d08648a0c4a7/Simulation/simulation.R), pinned to commit `847a1d2acacc82f36fc5d0ff49c8d08648a0c4a7`. This contribution follows that code's Gaussian equations and treatment logits. The PDF's displayed Bernoulli laws imply `logit P(A0=1)=-0.5+0.35X0-0.35U0` and `logit P(A1=1)=-0.5+0.5A0+0.35(X0+X1)+0.35(U0+U1)`; these differ from the pinned code's signs, given below. The Gaussian equations agree. Python independently implements the code's probability law using NumPy PCG64, so an R seed and a Python seed do not generate identical tables.
- **Population and sampling.** Each row is one independent synthetic subject, with treatment occasions `t=0,1` and an outcome after occasion 1. The row retains the subject's complete trajectory. The paper uses 1000 attempted replicate tables at each of `n=500,1000,4000,8000` subjects. Both treatments are nonabsorbing: all four histories `(0,0),(0,1),(1,0),(1,1)` are allowed. The once-treated rule of the paper's clinical application is not imposed on this simulation. There are no clusters or interference.

## DAG and identification

- **Variables and causal structure.** `X0` and `X1` are observed conventional covariates; `U0` and `U1` are latent confounders at the corresponding occasions. `A0,A1` are treatments, `Z0,Z1` are treatment-inducing proxies, `W0,W1` are outcome-inducing proxies, and `Y` is the final outcome. Treatment `A0` changes both `X1` and `U1`. Each latent confounder affects treatment, proxies, and the outcome. Proxy histories have no direct outcome arrows. Estimators receive exactly `X0,A0,Z0,W0,X1,A1,Z1,W1,Y`; `U0,U1` are never exported. The graph below is specified by its complete edge list for the single registered scenario.
- **DAG edges.** `X0 -> A0, U0 -> A0, A0 -> Z0, X0 -> Z0, U0 -> Z0, X0 -> W0, U0 -> W0, A0 -> X1, X0 -> X1, A0 -> U1, U0 -> U1, A0 -> A1, X0 -> A1, X1 -> A1, U0 -> A1, U1 -> A1, A0 -> Z1, A1 -> Z1, X0 -> Z1, X1 -> Z1, U0 -> Z1, U1 -> Z1, X0 -> W1, X1 -> W1, U0 -> W1, U1 -> W1, A0 -> Y, A1 -> Y, X0 -> Y, X1 -> Y, U0 -> Y, U1 -> Y`
- **Assumptions.** Subjects are independent, treatment histories are consistent with their potential outcomes, and there is no interference. Independent disturbances give sequential randomization conditional on the full observed and latent covariate histories; ordinary sequential randomization using measured covariates alone fails. The proximal exclusions require that `Z0,Z1` have no direct effect on `Y`, that `W0` is unaffected by treatment and proxy interventions, and that `W1` is unaffected by `A1` or proxy interventions. Prior `A0` may affect `W1` through `X1,U1`. Logistic assignment gives positive probability for either treatment at every finite history; unbounded Gaussian histories do not give a uniform global overlap bound. Proximal identification further invokes the source's sequential proxy relevance/completeness and bridge existence conditions. The conditional loading matrices of the two `W` proxies and two `Z` proxies on `(U0,U1)` have determinants `0.8075` and `-0.5625`, respectively. These provide rank checks; the explicit recursive outcome bridges below check the required mean identities for this law rather than treating proxy correlation alone as proof of completeness.

## Variables and data-generating process

- **Variables and observed input.** One wide row is one subject. Observed columns, in order, are `X0,A0,Z0,W0,X1,A1,Z1,W1,Y`. `A0,A1` are binary; the covariates, proxies, latent confounders, and outcome are real valued in arbitrary synthetic units. All continuous innovations have standard deviation `0.5`. The schema documents `U0,U1` as latent, but neither is a generated-table column. The parameter `n` counts subjects, not visits.
- **Draw order and scenarios.** The only registered scenario is `author_code_original`, with fixed coefficients. At subject level the draw order is `X0,U0,A0,Z0,W0,X1,U1,A1,Z1,W1,Y`. Gaussian innovations, treatment randomizations, and subjects are mutually independent except for the dependencies in the equations. The implementation uses a local `Generator(PCG64(seed))`. No parameter is drawn or shared randomly at table level. Zero coefficient slots retained in the source vectors do not create `Z0 -> Z1`, `W0 -> W1`, direct `W -> Y`, or treatment-interaction edges. The source's nuisance-model misspecifications change estimators, not the registered DGP.

### Structural equations

- **Structural parents.** `X0 -> A0, U0 -> A0, A0 -> Z0, X0 -> Z0, U0 -> Z0, X0 -> W0, U0 -> W0, A0 -> X1, X0 -> X1, A0 -> U1, U0 -> U1, A0 -> A1, X0 -> A1, X1 -> A1, U0 -> A1, U1 -> A1, A0 -> Z1, A1 -> Z1, X0 -> Z1, X1 -> Z1, U0 -> Z1, U1 -> Z1, X0 -> W1, X1 -> W1, U0 -> W1, U1 -> W1, A0 -> Y, A1 -> Y, X0 -> Y, X1 -> Y, U0 -> Y, U1 -> Y`

For each subject `i=1,...,n`, suppress the subject index in the equations. Define the mutually independent Gaussian innovation set and logistic link by

```math
\mathcal E=\{X0,U0,Z0,W0,X1,U1,Z1,W1,Y\},\qquad
\epsilon_v\mathrel{\overset{\mathrm{ind}}\sim}N(0,0.5^2)\quad(v\in\mathcal E),
\qquad \operatorname{expit}(s)=\frac{1}{1+\exp(-s)}.
```

The full sequential sampling laws are

```math
X0=-0.35+\epsilon_{X0},\qquad U0=0.35+\epsilon_{U0},
```

```math
p_0=\operatorname{expit}(-0.5-0.35X0+0.35U0),\qquad
A0\mid X0,U0\sim\operatorname{Bernoulli}(p_0),
```

```math
Z0=0.2+0.5A0+0.5X0+0.75U0+\epsilon_{Z0},\qquad
W0=0.2+0.5X0-0.95U0+\epsilon_{W0},
```

```math
X1=0.2+0.7A0+0.7X0+\epsilon_{X1},\qquad
U1=0.2+0.7A0+0.7U0+\epsilon_{U1},
```

```math
p_1=\operatorname{expit}\{-0.5+0.5A0-0.35(X0+X1)+0.35(U0+U1)\},\qquad
A1\mid A0,X0,X1,U0,U1\sim\operatorname{Bernoulli}(p_1),
```

```math
Z1=0.2+0.5(A0+A1)+0.5(X0+X1)-0.75(U0+U1)+\epsilon_{Z1},
```

```math
W1=0.35+0.45(X0+X1)-0.85(U0+U1)+\epsilon_{W1},
```

```math
Y=-1.3+A1+1.14A0+0.5X1-0.7U1+0.2X0-0.7U0+\epsilon_Y.
```

The two Bernoulli draws use independent treatment disturbances, independent of all Gaussian innovations; their dependence on history is entirely through the displayed probabilities. Under an intervention, replace the corresponding treatment sampling law by `A0=a0` and `A1=a1` and retain all downstream equations.

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| `i,n,t` | Sampling and time indices | `i=1,...,n` independent subjects; `t=0,1` treatment occasions; subject indices are suppressed above. |
| `X0,U0` | Baseline covariate and latent confounder | Independent normals with means `-0.35,0.35` and common standard deviation `0.5`; only `X0` is observed. |
| `A0,A1` | Binary treatments | Bernoulli probabilities `p0,p1` in the displayed laws; neither treatment is absorbing. |
| `Z0,W0` | Baseline proxy pair | Gaussian equations with coefficient vectors `(0.2,0.5,0.5,0.75)` on `(1,A0,X0,U0)` and `(0.2,0.5,-0.95)` on `(1,X0,U0)`, respectively. Both are observed. |
| `X1,U1` | Follow-up covariate and latent confounder | Intercept `0.2`, prior-treatment coefficient `0.7`, own-baseline coefficient `0.7`, innovation standard deviation `0.5`; only `X1` is observed. |
| `Z1` | Follow-up treatment-inducing proxy | Intercept `0.2`; coefficients `0.5` for each treatment and observed covariate, and `-0.75` for each latent confounder; observed. |
| `W1` | Follow-up outcome-inducing proxy | Intercept `0.35`; coefficients `0.45` for each observed covariate and `-0.85` for each latent confounder; observed. |
| `Y` | Final continuous outcome | Intercept `-1.3`; coefficients `1,1.14,0.5,-0.7,0.2,-0.7` on `(A1,A0,X1,U1,X0,U0)`; observed. |
| `p0,p1` | Conditional treatment probabilities | Logistic indices have coefficients `(-0.5,-0.35,0.35)` on `(1,X0,U0)` and `(-0.5,0.5,-0.35,-0.35,0.35,0.35)` on `(1,A0,X0,X1,U0,U1)`. |
| `expit,s` | Logistic function and argument | `expit(s)=1/(1+exp(-s))` for real `s`. |
| `E`, `v`, `epsilon_v` | Innovation labels and disturbances | In the displayed set `mathcal E`, `v` indexes nine independent mean-zero Gaussian innovations, each with standard deviation `0.5`, drawn separately for every subject. |
| `a0,a1,Y(a0,a1)` | Fixed treatment history and potential outcome | `a0,a1` belong to `{0,1}`; obtain `Y(a0,a1)` by intervening on both treatments in the same structural system. |
| `mu(a0,a1),beta0,beta1` | Population arm mean and MSMM parameters | `mu(a0,a1)=E[Y(a0,a1)]=beta0+beta1(a0+a1)`; `beta0=-1.949`, primary scalar `beta1=1`. |
| `h1,h0` | Recursive outcome bridge functions | Explicit fixed-coefficient functions in the truth check below; their arguments are observed proxies/covariates and fixed treatments. The coefficients are derived locally from the pinned law. |
| `r,Wt*,Zt*` | Comparator misspecification transforms | `r(v)=expit(5v)`; `Wt*=r(Wt)`, `Zt*=r(Zt)` for `t=0,1`; these alter working models only. |
| `seed` | Local random stream identifier | Passed to NumPy PCG64 for each table; local smoke seed `1729`, explicit source-reference seed `8717`, intervention-check seed `90421`. |

## Data-generating process and estimand

- **Estimand.** MSMM treatment effect. The primary scalar is the coefficient $\beta_1$ in the population marginal structural mean model $\mu(a0,a1)=E[Y(a0,a1)]=\beta_0+\beta_1(a0+a1)$ over iid subjects from the specified baseline population, with outcome measured after occasion 1. Equivalently, $\beta_1=\{E[Y(1,1)]-E[Y(0,0)]\}/2=1$ outcome unit per additional treated period. The sustained-treatment versus never-treated contrast is $2$, a secondary quantity rather than the scalar target returned by the interface.
- **Truth check.** Intervening on both treatments gives $E[X1(a0)]=-0.045+0.7a0$ and $E[U1(a0)]=0.445+0.7a0$. Substitution into the outcome equation yields $\mu(a0,a1)=-1.949+a0+a1$. Thus the four means for histories `00,01,10,11` are `-1.949,-0.949,-0.949,0.051`. The source driver stores an intercept of `-1.9488706` without a precision guarantee; the exact structural value differs by `0.0001294`. Its primary slope agrees at `1`. The included `truth.py` propagates these means using exact rational arithmetic on the configured decimal coefficients and reports only the final floating-point conversion error in `estimated_error`.

An independent local derivation gives the outcome bridges

```math
h_1(w1,a0,a1,x0,x1)=-\frac{27}{17}+1.14a0+a1+\frac{14}{17}w1+\frac{11}{85}x1-\frac{29}{170}x0,
```

```math
h_0(w0,a0,a1,x0)=-\frac{1511}{950}+a0+a1+\frac{119}{95}w0-\frac{29}{380}x0.
```

Taking the conditional expectation of `h1` over `W1` recovers the outcome conditional mean, and recursively integrating `X1,U1` gives `-1.34+a0+a1+0.55X0-1.19U0`, the conditional expectation of `h0`. The independent verifier checks both coefficient identities exactly and checks that `E[h0]` equals each structural arm mean. These numerical bridge coefficients are derived for this contribution; they are not transcribed numerical claims from the article. The verifier also compares 4096 generated observations with separately written source equations and uses 200000 fixed-seed intervention draws to check the absolute arm means. All seven local verifier checks passed. The largest source-reference discrepancy was below `9e-16`; the intervention mean error was about `1.73` Monte Carlo standard errors, below the configured `7`-standard-error diagnostic limit. Monte Carlo uncertainty does not determine the exact truth routine's error bound.

## Benchmark comparison

- **Output and comparator.** Each method should return a point estimate of `beta1`, its estimated standard error, and a 95% confidence interval using the same observed table. The source comparison includes proximal outcome regression (POR), proximal inverse probability weighting (PIPW), and proximal doubly robust estimation (PDR), alongside a conventional doubly robust estimator that conditions on measured covariate and proxy histories while assuming ordinary sequential randomization. Reproduce correctly specified outcome/treatment bridges and source working-model misspecifications using `Wt*=expit(5Wt)` or `Zt*=expit(5Zt)` in place of the corresponding proxy. The eight proximal configurations are POR correct/incorrect outcome bridge, PIPW correct/incorrect treatment bridge, and PDR with both correct, outcome bridge incorrect, treatment bridge incorrect, or both incorrect. The conventional DR comparator supplies the ninth configuration. No estimator receives `U0,U1` or intervention outcomes.
- **Scoring and replication.** The proposed source-comparable benchmark uses 1000 attempted tables separately at each `n=500,1000,4000,8000`, with one seed per table and a shared table across methods. Report bias, empirical standard error, average estimated standard error, 95% interval coverage, interval length, and failure counts against the exact target `beta1=1`. Report each sample size and working-model configuration separately. Point-estimate metrics use finite estimates with their valid/attempted denominators; interval metrics use valid intervals with their denominators. Also report coverage over all attempted runs with failed intervals counted as noncoverage. Do not silently discard convergence failures or extreme estimates. The local package check validates generation and truth; the full estimator comparison and coverage study have not been run.

## Materials and access

- **Public materials.** The DOI, arXiv version, and immutable author-code file links above identify the source. The contribution folder contains an independent Python expression of the statistical equations and original explanatory text. It does not redistribute the article PDF, author R code, or study data. No explicit `LICENSE` was found in the pinned author repository; reuse of externally linked materials remains subject to their owners' terms and maintainer review.
- **Reproduction and protected materials.** The matching local folder and ZIP contain `collection.json`, `config.json`, `generator.py`, `truth.py`, `verify.py`, `schema.csv`, `requirements.txt`, `card.md`, and the local check artifacts. From `DGP_学生参考包`, run `python -B collect.py check ../DGP/P2/proximal-ying-2023-longitudinal-v1 --run --n 128 --seed 1729`. Local verification uses Python `3.12.14` and NumPy `2.3.5`; requirements pin NumPy. No protected parameter, restricted dataset, or external download is needed to generate and check a table. AI assistance was used to compare source versions, derive bridge coefficients and truth, and draft the independent implementation and documentation; those choices remain open to scientific review. The contribution is generated locally for review; no GitHub submission is part of this deliverable.
