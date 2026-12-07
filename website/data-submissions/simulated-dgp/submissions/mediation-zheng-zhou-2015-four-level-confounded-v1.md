# Four-level mediator with hidden mediator–outcome confounding

## Research question

- **Primary domain.** mediation
- **Keywords.** Categorical mediator; Multilevel mediation; Hidden mediator–outcome confounding; Natural indirect effect.
- **Question and intended use.** Estimate a population natural indirect effect (NIE) when a binary intervention activates one of three nonzero mediator categories and a hidden variable affects both category assignment and outcome.
- **Behavior under test.** Ordinary outcome regression on the observed mediator can be biased because U affects both M and Y. The causal NIE is a probability-weighted combination of the three category effects, not one of the controlled-effect coefficients.

## Study design and data source

- **Motivation and references.** Zheng and Zhou (2015), [*Causal Mediation Analysis in the Multilevel Intervention and Multicomponent Mediator Case*](https://doi.org/10.1111/rssb.12082), JRSS-B 77(3), 581–615, §2.1 and §6.1 Scenario II (local journal PDF pp.3–4 and 19–22). The source reports category-level controlled effects; this packet derives a population NIE from the same Scenario II generator. The source's displayed logit conditions omit U on the left but contain U on the right, so the equations here explicitly condition on U. The paragraph does not specify treatment probability; we fix randomized P(Z=1)=0.5. These are declared adaptations.
- **Population and sampling.** Independent individuals; n=400 per proposed table, matching the source's small-sample setting. All structural coefficients remain fixed across replicate tables. The local collector check used n=128.

## DAG and identification

- **Variables and causal structure.** Observed baseline V1,V2 and hidden U affect the categorical mediator M; V1,V2,U also affect Y. Randomized Z changes M but has no direct arrow to Y. U is hidden mediator–outcome confounding, so a generic sequential-ignorability estimator is not justified by the observed data alone. The source's additional model assumptions support its controlled-effect approach; the benchmark oracle is defined by the fully specified structural generator.
- **DAG edges.** `Z -> M, V1 -> M, V2 -> M, U -> M, V1 -> Y, V2 -> Y, U -> Y, M -> Y`
- **Edge scope.** The two V variables and U are mutually independent roots; Z is independent of all three. U is never exported to the estimator.
- **Assumptions.** Consistency, no interference, randomized treatment, independent subjects, and the stated structural coupling of mediator and outcome worlds. The reported NIE is a generator-defined causal truth, not a claim of nonparametric identification from observed rows.

## Variables and data-generating process

- **Variables and observed input.** One row contains V1, V2, Z, M and Y. V1,V2,Y are real; Z is binary; M has integer values 0,1,2,3. U and all disturbances remain hidden.
- **Draw order and scenarios.** Draw V1,V2 independently from N(0,1), U from Uniform(0,1), randomized Z from Bernoulli(0.5), mediator category and then outcome. The sole scenario is Scenario II in source §6.1 with n=400 proposed for evaluation.

### Structural equations

- **Structural parents.** `Z -> M, V1 -> M, V2 -> M, U -> M, M -> Y, V1 -> Y, V2 -> Y, U -> Y`

For Z=0 set M=0. For Z=1 set category weights `w1=exp(-V1+U)`, `w2=exp(V2-U)` and `w3=1`, then sample M in {1,2,3} with probabilities `wj/(w1+w2+w3)`. Draw independent `epsilon~N(0,0.1^2)` and set

```math
\begin{aligned}
Y&=0.5\mathbf{1}(M=1)+\mathbf{1}(M=2)+1.5\mathbf{1}(M=3)+V_1+V_2+2U+\epsilon,\\
\epsilon&\sim\mathcal N(0,0.1^2).
\end{aligned}
```

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| Z | Randomized intervention | Bernoulli(0.5), a declared assignment adaptation. |
| M | Four-level observed mediator | 0 under Z=0; categories 1–3 under Z=1. |
| V1,V2 | Observed baseline covariates | Independent standard normal. |
| U | Hidden mediator–outcome confounder | Uniform(0,1). |
| Y | Continuous outcome | Category effect plus V1+V2+2U and N(0,0.1²) error. |

## Data-generating process and estimand

- **Estimand.** `NIE(1,0)=E[Y(1,M(1))-Y(1,M(0))]`. Because M(0)=0, this is the expectation over V1,V2,U of `(0.5w1+w2+1.5w3)/(w1+w2+w3)`. Numerical integration gives **0.90303964 outcome units**. No Z term enters the outcome equation, so `NDE(1,0)=0`.
- **Truth check.** A 262144-point three-dimensional low-discrepancy integral gives 0.9030396430, with a coarser-grid difference of 0.000000826. An independent 400000-draw random integral gives 0.9029008393 (Monte Carlo SE 0.0002685852). The student collector's truth, independent verifier, replay and schema checks pass with tolerance 0.00002.

## Benchmark comparison

- **Output and comparator.** Request an NIE point estimate and 95% interval where supported. Compare approaches that address hidden mediator–outcome confounding under the source assumptions with a source-model oracle; a plain regression coefficient is only a deliberately misspecified reference.
- **Scoring and replication.** Propose 200 independent n=400 tables; report bias, RMSE, interval coverage/length where available and failure rate across all attempts. These are proposed evaluations, not observed benchmark results.

## Materials and access

- **Public materials.** DOI and journal paper above. No source PDF is redistributed.
- **Reproduction and protected materials.** Private candidate ZIP `mediation-zheng-zhou-2015-four-level-confounded-v1.zip` includes the independently written generator, config, schema, truth, verifier and successful collector smoke report. The ZIP stays outside GitHub. Scientific source and duplication review remain pending.
