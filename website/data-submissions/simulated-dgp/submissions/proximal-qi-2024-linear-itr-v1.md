# Proximal value inference for baseline treatment rules with a linear outcome bridge

## Research question

- **Primary domain.** `proximal`
- **Keywords.** Unmeasured confounding; Gaussian proxies; Individualized treatment regimes; Policy value; Linear outcome bridge
- **Question and intended use.** How accurately can proximal estimators infer the mean outcome under the population-optimal treatment rule restricted to observed baseline covariates? This local simulation contribution reconstructs the linear-bridge mechanism in Qi, Miao and Zhang, with its original L1/L2 coefficient settings. It is a candidate for scientific review and subsequent value-inference evaluation. L1/L2 are two scenarios of one mechanism family.
- **Behavior under test.** Measured baseline covariates do not remove latent confounding. Two proxies and compatible bridge functions enable value identification. In L1 the globally optimal rule also needs unobserved U; in L2 it already depends only on baseline X. Both scenarios here target the optimal **X-only** rule, so their scalar targets are comparable. The eight added irrelevant covariates assess nuisance feature handling and do not create effective high-dimensional confounding.

## Study design and data source

- **Motivation and references.** [Qi, Zhengling; Miao, Rui; Zhang, Xiaoke (2024), Proximal Learning for Individualized Treatment Regimes Under Unmeasured Confounding](https://doi.org/10.1080/01621459.2022.2147841), *Journal of the American Statistical Association* 119(546), 915-928. The supplied implementation reference is [arXiv:2105.01187v4, 2022-12-23](https://arxiv.org/abs/2105.01187v4), §6.1/Table 3 (PDF pp.23-25), §6.2 (pp.25-26), Supplement S4 (numbered §12, pp.50-59), and Supplement S5/Table 7 (p.64). The local PDF is the 74-page preprint-plus-supplement, not the journal typeset file. Its SHA-256 is `158be44d08d7dd81a47ae91c0654d42bfbe8947740412b9558ba57c9089ad633`. [Author simulation code](https://github.com/rui-miao/ProxITR/blob/bdec96bbabed73b6d80ded7e39369d7918d3fc56/data/simu_setting.py) is pinned to commit `bdec96bbabed73b6d80ded7e39369d7918d3fc56`. The active normal/linear laws agree with that code. This package preserves manuscript treatment coding -1/+1 and irrelevant Uniform(-1,1) draws; the code uses 0/1 and Uniform(0,1). It also uses a new explicit PCG64 seed schedule. No equation-by-equation comparison against the journal typeset file is claimed.
- **Population and sampling.** One iid subject per row, one treatment decision and a continuous outcome; larger Y is preferable. The source policy-learning experiments use 100 replicates at n=2000 and 5000, with a 500,000-row noise-free test set. The source's value-inference supplement uses 1000 replicates. This contribution supplies the generator and scalar truth checks, not completed policy training or CI coverage experiments. Local checks use n=128 and seed 1729. The proposed inference comparison uses 1000 attempted tables at each n and scenario, seed `174000+r` for replicate r=1,...,1000; reuse each table across estimators. Coefficients are fixed per scenario; individuals share no random cluster effects.

## DAG and identification

- **Variables and causal structure.** The paper's two active baseline L coordinates are renamed X1,X2. X denotes this active vector in the DAG; X3,...,X10 are independent nuisance baseline inputs. U is an unobserved confounder, A is treatment, Z the inducing proxy and W the outcome proxy; Y is the endpoint. In a causal refactor, X and U precede treatment, A affects Z and Y, and W affects Y. Z is used for estimation, not to choose this baseline rule. The observed simulation order drawing `(Z,W,U)|A,X` is a joint-law factorization and does not imply A causes U.
- **DAG edges.** `X -> U, X -> A, X -> Z, X -> W, X -> Y, U -> A, U -> Z, U -> W, U -> Y, A -> Z, A -> Y, W -> Y`
- **Assumptions.** Independent subjects, consistency, no interference and treatment positivity for finite X,U; latent exchangeability given U,X; proxy exclusions `(A,Z) independent of (Y(a),W) given U,X`; nondegenerate relevant Gaussian proxies and existence of the outcome and treatment bridges below. The normal support does not ensure uniform overlap. W has no treatment parent given U,X but may affect Y. The fixed value target uses a baseline-only rule, avoiding decisions based on post-treatment Z. General completeness follows the source Gaussian conditions and is not proved by a finite numerical check.

```mermaid
flowchart LR
X["X (active baseline covariates)"] --> U["U (unobserved confounder)"]
X --> A["A (treatment)"]
X --> Z["Z (inducing proxy)"]
X --> W["W (outcome proxy)"]
X --> Y["Y (outcome)"]
U --> A
U --> Z
U --> W
U --> Y
A --> Z
A --> Y
W --> Y
R["R (eight irrelevant baseline covariates)"]
```

## Variables and data-generating process

- **Variables and observed input.** All estimators receive the same 14-column numeric table: `X1,...,X10,A,Z,W,Y`. X1,X2,Z,W,Y are real-valued; X3,...,X10 lie in [-1,1]. A takes only -1,+1 and is declared integer since this interface's binary dtype means 0/1. U, latent propensities, bridge values, potential outcomes and reference values are never data columns. Dimension is 12 non-treatment/non-outcome inputs, with four active inputs (X1,X2,Z,W); baseline-only dimension is 10 with two active coordinates. R in the diagram denotes the eight nuisance columns.
- **Draw order and scenarios.** Draw X1,X2 and independent R, then T conditional on X and A=2T-1, then the correlated normal vector `(Z,W,U)|A,X`, then Y with independent uniform noise. L1 uses c4=.25 and L2 uses c4=0; the other parameters stay fixed. Both scenarios retain the original linear bridge. No nonlinear N1/N2 scenario is implemented in this package. All random parameters and noises are row-level except for fixed scenario coefficients. `Generator(PCG64(seed))` makes local replay deterministic within the pinned numerical environment; draws are not intended to match the authors' stream bitwise.

### Structural equations

- **Structural parents.** `X -> U, X -> A, X -> Z, X -> W, X -> Y, U -> A, U -> Z, U -> W, U -> Y, A -> Z, A -> Y, W -> Y`

The original conditional sampling law, for each subject i, is given below. All rows are iid; independent uniforms and normal innovations generate the stated conditional draws. Let expit(v)=1/(1+exp(-v)).

```math
X_{i1},X_{i2}\overset{ind}{\sim}N(0.25,0.25^2),\quad
X_{ij}\overset{ind}{\sim}\operatorname{Uniform}(-1,1)\ (j=3,\ldots,10),\quad
S_i=X_{i1}+X_{i2},\quad p_i=\operatorname{expit}(-0.125S_i).
```

```math
T_i\mid X_i\sim\operatorname{Bernoulli}(p_i),\quad A_i=2T_i-1,\quad
\begin{pmatrix}Z_i\\W_i\\U_i\end{pmatrix}\Bigm|T_i,X_i
\sim N\!\left[
\begin{pmatrix}.25+.25T_i+.25S_i\\.25+.125T_i+.25S_i\\.25+.25T_i+.25S_i\end{pmatrix},
\begin{pmatrix}1&.25&.5\\.25&1&.5\\.5&.5&1\end{pmatrix}\right].
```

```math
m_i=.125+.125S_i+.5U_i,\quad
\epsilon_{Yi}\sim\operatorname{Uniform}(-1,1),\quad
Y_i=2+.5T_i+.25S_i+T_i(3X_{i1}-5X_{i2})+2W_i+(6+c_4T_i)m_i+\epsilon_{Yi},\quad
c_4=\begin{cases}.25&\mathrm{L1},\\0&\mathrm{L2}.\end{cases}
```

For causal interpretation, an equivalent generative order with the declared parent edges is: generate X, draw a baseline mixture U, draw A using the latent propensity e, then draw Z,W and Y. The mixture selector is an internal disturbance for U, not the treatment; the following conditional normal innovations are mutually independent and independent of the treatment uniform and outcome noise.

```math
U_i\mid X_i\sim(1-p_i)N(.25+.25S_i,1)+p_iN(.5+.25S_i,1),\quad
e_i=\operatorname{expit}(-.09375-.1875S_i+.25U_i),\quad
T_i\mid U_i,X_i\sim\operatorname{Bernoulli}(e_i),\quad A_i=2T_i-1,
```

```math
\epsilon_{Wi},\epsilon_{Zi}\overset{ind}{\sim}N(0,1),\quad
W_i=.125+.125S_i+.5U_i+\sqrt{.75}\epsilon_{Wi},\quad
Z_i=.125+.125S_i+.125T_i+.5U_i+\sqrt{.75}\epsilon_{Zi}.
```

Y(a) replaces T in the outcome equation by I(a=1), leaving X,U,W fixed. This refactor and the source observation-order recipe define the same joint law. Define the bridges, marginal arm means and rule explicitly:

```math
h(W,a,X)=2+.5I(a=1)+8W+.25S+I(a=1)(c_4W+3X_1-5X_2),\quad
q(Z,a,X)=1+\exp\{a(.25-.5Z-.125I(a=1)+.25S)\}.
```

```math
M(X)=.25+.25S+.125p(X),\quad
\mu_{-1}(X)=2+.25S+8M(X),\quad
C(X)=.5+3X_1-5X_2+c_4M(X),\quad
\mu_{+1}(X)=\mu_{-1}(X)+C(X),\quad
d_3^*(X)=\begin{cases}+1&C(X)\geq0,\\-1&C(X)<0.\end{cases}
```

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| i, n, j | Individual and coordinate indices | i=1,...,n independent rows; j=3,...,10 identifies nuisance coordinates; proposed n=2000,5000. |
| X, X1,X2,S | Active baseline information | Paper L renamed X; X1,X2 independently Normal(.25,.25 squared); S=X1+X2. |
| R,X3,...,X10 | Irrelevant observed inputs | Eight iid Uniform(-1,1) draws independent of the active mechanism, not new confounders. |
| T,A,a | Treatment indicator, observed treatment and intervention | T=I(A=1), A=2T-1; a is fixed at -1 or +1. T is not exported. |
| p,e | Observed and latent propensity | p=expit(-.125S); e=expit(-.09375-.1875S+.25U). Neither oracle is an input column. |
| Z,W,U,Sigma | Proxies and latent confounder | Conditional normal means and 3-by-3 covariance are fully specified in the displayed law. U is internal; Z,W are observed. |
| m | Conditional proxy mean | E[W given U,X]=.125+.125S+.5U; distinct from M, which marginalizes U. |
| epsilon_W,epsilon_Z,epsilon_Y | Independent disturbances | First two standard normal; outcome uniform on [-1,1]. Independent across subjects and conditional draws. |
| c0,c1,c2,c3,c4,c5,omega | Source Table 3 coefficients | c0=2,c1=.5,c2=8,c3=(.25,.25),c5=(3,-5),omega=2; c4=.25 in L1 or 0 in L2. Fixed within each table. |
| h,q | Outcome and treatment bridges | Explicit formulas above; compatible with Gaussian exclusion and MGF identities. |
| M,mu_minus,mu_plus,C | Marginal proxy mean, arm means and contrast | M=E[W given X]; mu_a=E[Y(a) given X]; all displayed with fixed coefficients. |
| d3*,V | Fixed baseline-optimal rule and value | d3* chooses +1 iff C>=0; V=E[Y(d3*(X))]. |
| phi,Phi | Normal density and CDF | Standard normal functions used only in the independent population truth integration below. |

## Data-generating process and estimand

- **Estimand.** Policy value. $V(d_3^*)=E[Y(d_3^*(X))]=E[\mu_{-1}(X)+\max\{C(X),0\}]$, maximizing mean outcome over baseline-only rules. This matches the source's value-inference target in Supplement S5. It is not the value of a random newly learned rule, nor an ATE. For the proposed fixed-policy inference comparison, every estimator is given the same deterministic d3* query function without U or oracle nuisances. A separate learning task would need training/evaluation splits and its own uncertainty analysis.
- **Truth check.** S is Normal(.5,1/8) and H=3X1-5X2 conditional on S is Normal(-S,2). Let B(S)=2+.25S+8M(S), c(S)=.5-S+c4 M(S), z=c(S)/sqrt(2). Then V=E[B(S)+sqrt(2)phi(z)+c(S)Phi(z)]. Gauss-Hermite orders 32/64 agree to numerical precision; an independent composite Simpson calculation with 2048/4096 panels on standardized S in [-10,10] checks the reference. The registered population values are **L1: 6.244968358502206; L2: 6.190941007786055**. Table 7 instead reports 6.258 and 6.203. This difference is retained for scientific review; the source does not establish a seed/error analysis that explains it. The package uses the integrated population target. Numerical tolerance is 1e-9; refinement plus a floating-point floor is a precision diagnostic, not a rigorous general bound. Independent causal-factorization Monte Carlo uses 200,000 subjects and reports its own standard error; it also checks bridge moments and an L2 Gaussian positive-part special case.

## Benchmark comparison

- **Output and comparator.** The proposed fixed-policy task asks for a value estimate and 95% CI for the supplied d3*. Use the source doubly robust proximal value estimator, with outcome-bridge and treatment-bridge estimators as comparisons. Include an observed-X-only IPW or augmented estimator as a diagnostic baseline, explicitly acknowledging its confounding bias. All receive the same X,A,Z,W,Y table and rule. Cross-fit estimated nuisance functions; never give any method U, the true bridges, true propensity or potential outcomes. An oracle U-based calculation is confined to private verification and is not a competing observed-data method.
- **Scoring and replication.** Attempt all 1000 planned replicates for each scenario at n=2000 and n=5000, using seeds 174001 through 175000 and matched tables across methods. Report each scenario/n cell separately; if pooled, weight the four cells equally. Report bias, RMSE/MSE, 95% coverage, mean interval length, finite-estimate fraction, nonconvergence and missing/invalid intervals. All attempted replicates remain in the denominator of a failure rate; report coverage among valid intervals and unconditional success-and-coverage separately. Do not silently discard unstable estimates or assign a point-estimate penalty without a preregistered rule. This is a proposed comparison: the current deliverable executes only source reconstruction, finite sample/replay checks, truth integration and independent verification.

## Materials and access

- **Public materials.** Links to the journal DOI, exact arXiv version and immutable author simulation file are above. Author software is [MIT licensed](https://github.com/rui-miao/ProxITR/blob/bdec96bbabed73b6d80ded7e39369d7918d3fc56/LICENSE); the notice is retained in the contribution folder. Article copyright is separate. This contribution contains mathematical reconstruction and original local-interface code, not the article PDF, source training library or real SUPPORT data.
- **Reproduction and protected materials.** The sibling folder `proximal-qi-2024-linear-itr-v1/` and corresponding ZIP contain collection.json, card.md, config.json, schema.csv, generator.py, truth.py, verify.py, requirements.txt, the license notice and local check evidence. Exact settings and check seeds are present for local scientific review; no official hidden evaluation assets have been created. Use Python >=3.11 with the pinned `numpy==2.3.5` (tested Python 3.12.14). From `DGP_学生参考包`, run `python collect.py check ../DGP/P4/proximal-qi-2024-linear-itr-v1 --run --n 128 --seed 1729`; this checks both scenarios. Then `python collect.py pack ../DGP/P4/proximal-qi-2024-linear-itr-v1 --out ../DGP/P4/proximal-qi-2024-linear-itr-v1.zip`. ZIP output must not already exist. The ZIP contains per-file SHA-256 hashes; this proposal remains outside it. AI helped extract and independently audit equations, implement the mechanism and draft documentation; human scientific acceptance remains pending. All deliverables are local and no GitHub submission is made.
