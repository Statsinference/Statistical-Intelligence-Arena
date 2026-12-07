# A four-mediator natural indirect effect under complete front-door mediation

## Research question

- **Primary domain.** mediation
- **Keywords.** Front-door identification; Four correlated mediators; Hidden exposure–outcome confounding; Natural indirect effect.
- **Question and intended use.** Estimate the joint natural indirect effect (NIE) of binary treatment through four observed continuous mediators when a hidden variable confounds treatment and outcome, yet every directed treatment–outcome path passes through the mediator vector.
- **Behavior under test.** A naive treated–untreated outcome contrast includes hidden-confounding association. The complete front-door model identifies the causal effect through the observed mediator vector.

## Study design and data source

- **Motivation and references.** Guo, Benkeser and Nabi (2026), [*Flexible Nonparametric Inference for Causal Effects under the Front-Door Model*](https://doi.org/10.1093/jrsssb/qkag122), JRSS-B; [author manuscript](https://arxiv.org/abs/2312.10234), §2 and Supplement S7.1 Simulation 1 (manuscript PDF pp.93–94). The source specifies this quadrivariate mediator sampling law and studies ATE/ATT. **Declared target adaptation:** under the paper's complete-mediation graph, register the joint NIE equal to ATE. The source prints `U|A,X` as part of an observational sampling decomposition; this packet uses Bayes reverse factorization to draw hidden U before A, preserving both that joint law and the graph's U→A direction. For four-dimensional M, the outcome's `U+M+X` is interpreted as `U+sum(Mj)+X`.
- **Population and sampling.** Independent subjects. Proposed n=1000 per table is within the source's simulation sizes of 250–8000. The local smoke check used n=128.

## DAG and identification

- **Variables and causal structure.** Observed X is a baseline cause of A, M and Y. Hidden U is a cause of A and Y. A affects four observed mediators M1–M4, which jointly affect Y. There is no A→Y direct path and no U→M path after conditioning on A and X. U is a pre-treatment latent variable in the causal model, despite the convenient printed observational conditional `U|A,X`.
- **DAG edges.** `X -> A, X -> U, U -> A, X -> M, A -> M, X -> Y, U -> Y, M -> Y`
- **Edge scope.** M denotes four correlated continuous mediator coordinates; their disturbances are correlated but neither mediator is defined as causing another. The arrow X→U is part of the reverse causal factorization used to realize the printed U|A,X law.
- **Assumptions.** Consistency, no interference, independent subjects, complete mediation of A on Y through M, no unmeasured A–M confounding conditional on X, and no unmeasured M–Y confounding conditional on A,X. These are front-door identifying conditions; U may confound A–Y.

## Variables and data-generating process

- **Variables and observed input.** One row contains X, A, M_1 through M_4 and Y: seven observed numeric columns. U, mixture component, covariance innovations and potential outcomes are not exported.
- **Draw order and scenarios.** Draw X, then U from its X-conditional mixture, then A from its Bayes posterior conditional on U,X. Draw correlated mediator noise, form M(A), and finally Y. This exactly matches the printed observational joint distribution while giving U no treatment parent.

### Structural equations

- **Structural parents.** `X -> U, X -> A, U -> A, X -> M, A -> M, X -> Y, U -> Y, M -> Y`

Set `p(X)=0.3+0.2X`, with `X~Uniform(0,1)`. The source's observational law is `P(A=1|X)=p(X)` and `U|A=a,X=x~N(1+a+x,1)`. The causal generator first draws U from the mixture `(1-p)N(1+x,1)+pN(2+x,1)`, then draws A with probability

```math
P(A=1\mid U=u,X=x)=\frac{p(x)\phi(u-2-x)}{[1-p(x)]\phi(u-1-x)+p(x)\phi(u-2-x)},\qquad p(x)=0.3+0.2x.
```

where phi is the standard normal density. Given A,X, draw a four-variate normal M with mean

    (1+A+X, -1-0.5A+2X, -1+2A+X, 1+0.5A-X)

and covariance matrix

    [[5,-1,0,2],[-1,6,1,0],[0,1,4,3],[2,0,3,7]].

Finally draw

```math
Y\mid U,M,X\sim\mathcal N\!\left(U+\sum_{j=1}^{4}M_j+X,\,1\right).
```

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| X | Observed baseline | Uniform(0,1). |
| U | Hidden exposure–outcome confounder | Pre-treatment mixture given X; not exported. |
| A | Observed binary treatment | Bayes posterior given U,X; marginal probability 0.3+0.2X. |
| M_1,...,M_4 | Observed correlated mediators | Four-variate normal with source mean and covariance. |
| Y | Observed continuous outcome | U plus sum of M and X, with variance-one Gaussian noise. |

## Data-generating process and estimand

- **Estimand.** `NIE(1,0)=E[Y(1,M(1))-Y(1,M(0))]`. The four treatment coefficients in the mediator means are `(1,-0.5,2,0.5)`. Because each mediator enters Y with coefficient one, the joint NIE is **3 outcome units**. The complete-mediation graph gives `NDE(1,0)=0`; NIE equals the source's ATE for this simulation law. This equality is a derived claim, not an assertion that the paper reports NIE by name.
- **Truth check.** A 200000-subject independent simulation of the reverse factorization recovered P(A=1)=0.400295, and conditional means E(U−X|A=0/1)≈1.0028/1.9952. Paired potential outcomes under fixed U,X and mediator/outcome innovations give NIE=3, NDE=0. The source covariance is positive definite; the student collector's replay, schema, truth and independent-verifier checks pass.

## Benchmark comparison

- **Output and comparator.** Request a joint NIE point estimate and 95% interval where supported. Compare front-door estimators from the paper with a source-model oracle. A naive treated–untreated difference is a confounded reference, not the target truth.
- **Scoring and replication.** Propose 200 independent n=1000 tables, reporting bias, RMSE, interval coverage/length where available and attempted-table failure rate. These are proposed evaluations.

## Materials and access

- **Public materials.** DOI and open author manuscript linked above; neither is redistributed.
- **Reproduction and protected materials.** Private candidate ZIP `mediation-guo-benkeser-nabi-2026-four-mediator-frontdoor-v1.zip` contains independently written generator, config, schema, truth, verifier and successful collector smoke report. The ZIP stays outside GitHub. Scientific source and duplication review remain pending.
