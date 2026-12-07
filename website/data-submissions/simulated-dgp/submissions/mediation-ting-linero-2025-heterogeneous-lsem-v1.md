# Heterogeneous mediation with MEPS-calibrated linear models

## Research question

- **Primary domain.** mediation
- **Keywords.** Heterogeneous mediation; Exposure–covariate interactions; Mediator–covariate interactions; MEPS-calibrated LSEM; Natural indirect effect.
- **Question and intended use.** Estimate the population natural indirect effect (NIE) of binary smoking exposure through continuous physical health when both the exposure-to-mediator path and mediator-to-outcome path vary with observed baseline features.
- **Behavior under test.** The conditional NIE is a product of two covariate-dependent functions. An estimator that assumes one constant mediated path misses this effect modification even though both conditional regression models are linear in their design features.

## Study design and data source

- **Motivation and references.** Ting and Linero (2025), [*Estimating Heterogeneous Causal Mediation Effects with Bayesian Decision Tree Ensembles*](https://doi.org/10.1080/01621459.2025.2491155), JASA, §4.3 and its author manuscript supplement; [public author code](https://github.com/vcbcmf/vcbcmf), especially `src/08_do_simulation_lsem.R`, `lib/lsem_mediate.R` and `data/meps.rds`. The authors fit mediator and outcome LSEMs to MEPS and use them as a simulation truth for heterogeneous direct and indirect effects. This packet retains those fitted regression coefficients and residual scales. **Declared adaptation:** replace the empirical joint MEPS covariate/treatment rows with independent synthetic draws from five-point marginal quantile grids and categorical marginal frequencies; draw treatment independently at the source marginal smoking rate. Only aggregate quantiles, frequencies and fitted coefficients are included. No participant-level MEPS rows are redistributed.
- **Population and sampling.** Independent synthetic individuals. The proposed evaluation table size is n=1000; the source data contain 16113 records and the source simulation uses a train/test split of them. The local student collector smoke check used n=128. All fitted LSEM coefficients and synthetic baseline margins stay fixed across replicates.

## DAG and identification

- **Variables and causal structure.** The observed baseline feature vector F is drawn before binary exposure A. A and F cause continuous mediator M; A, F and M cause continuous outcome Y. Independent mediator and outcome disturbances complete the structural model. The baseline distribution is an explicit product of finite grids and categorical distributions, unlike the original joint MEPS empirical distribution.
- **DAG edges.** `F -> M, F -> Y, A -> M, A -> Y, M -> Y`
- **Edge scope.** F denotes 22 exported baseline columns: five continuous transformed or original measurements and 17 one-hot categorical indicators. The constant intercept is internal. The A→M, A→Y and M→Y coefficients vary with F through interactions.
- **Assumptions.** Consistency, no interference, independent individuals, synthetic treatment randomized independently of F, independent mediator and outcome errors, and common structural functions across treatment worlds. Under this adapted law the conditional NIE is identified and equals the product of two feature-dependent paths.

## Variables and data-generating process

- **Variables and observed input.** Each row has 22 baseline numeric features, A, M and Y: 25 columns. The feature `log_income` is log(income+1000). Categorical variables are exported as one-hot indicators with the first level omitted. No source participant rows, fitted coefficients, disturbances or individual potential outcomes are table columns.
- **Draw order and scenarios.** For age, BMI, education, log income and poverty level, sample independently and uniformly from five fixed source-derived quantiles. For region, sex, marital status, race and seatbelt use independent categorical draws from source aggregate marginal frequencies. Draw A from Bernoulli at the source smoking fraction, about 0.1692422. Form M and then Y using the frozen LSEM coefficients.

### Structural equations

- **Structural parents.** `F -> M, F -> Y, A -> M, A -> Y, M -> Y`

Let f(F) be the 23-element design vector consisting of the intercept and the 22 exported baseline features. Frozen source-fitted coefficient vectors `b_M`, `tau`, `b_Y`, `zeta` and `d` have length 23. Draw independent Gaussian errors with standard deviations 0.99706666 and 1.57577758 and form

```math
\begin{aligned}
M&=b_M^{\mathsf T}f(F)+A\,\tau^{\mathsf T}f(F)+\epsilon_M,\\
Y&=b_Y^{\mathsf T}f(F)+A\,\zeta^{\mathsf T}f(F)+M\,d^{\mathsf T}f(F)+\epsilon_Y.
\end{aligned}
```

The source R formulas are `phealth ~ smoke*(age+bmi+edu+log(income+1000)+povlev+region+sex+marital+race+seatbelt)` and `logY ~ (smoke+phealth)*(same baseline terms)`. The private config freezes their fitted coefficient vectors without including individual MEPS records.

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| F | Observed baseline features | Five finite-grid continuous features and five one-hot encoded categorical groups. |
| A | Observed smoking exposure | Bernoulli with source marginal smoking probability; randomized in this adaptation. |
| M | Observed mediator | Physical-health score, continuous Gaussian LSEM. |
| Y | Observed outcome | Log outcome, continuous Gaussian LSEM. |
| tau(F), d(F), zeta(F) | Conditional path functions | Treatment-to-mediator, mediator-to-outcome, and direct treatment functions. |

## Data-generating process and estimand

- **Estimand.** `NIE(1,0)=E[Y(1,M(1))-Y(1,M(0))]=E[tau(F)d(F)]` under the declared synthetic product distribution of F. Exact finite-group moment calculation gives **0.106744340027 outcome units**. The corresponding average natural direct effect is `E[zeta(F)]=−0.150837949351`. These differ from the empirical MEPS covariate distribution's LSEM averages, NIE=0.106493591193 and NDE=−0.116054704475. The empirical values are source-reproduction checks, **not** the benchmark truths for this adapted packet.
- **Truth check.** The source empirical averages were independently reproduced by R coefficient products and full `predict(lm)` nested-outcome substitution. For the adapted finite-product baseline, an exact mean/covariance identity produces the registered NIE; an independent 200000-draw Monte Carlo check gave 0.1068804 with SE 0.0001414, consistent with 0.10674434. The student's 128-row collector replay, schema, truth and verifier checks pass.

## Benchmark comparison

- **Output and comparator.** Request a population NIE point estimate and 95% interval where supported. Compare heterogeneous mediation methods with a correctly specified LSEM reference that includes the displayed interactions. The source's BCMF/BART approach is another candidate comparator; its fitting cache is not necessary to generate this LSEM-truth DGP.
- **Scoring and replication.** Propose 200 independently seeded n=1000 tables, reporting bias, RMSE, interval coverage/length when available and all-attempt failure rate. These are proposed evaluations, not results of this submission.

## Materials and access

- **Public materials.** Paper DOI, author manuscript and public code/data repository linked above. Participant-level MEPS records are not redistributed.
- **Reproduction and protected materials.** Private candidate ZIP `mediation-ting-linero-2025-heterogeneous-lsem-v1.zip` contains fitted coefficients, aggregate marginal summaries, independently written generator, truth, verifier and collector smoke check. It stays outside GitHub. Scientific source fidelity, rights and mechanism distinctness remain pending.
