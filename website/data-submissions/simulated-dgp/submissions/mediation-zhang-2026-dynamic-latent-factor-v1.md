# Dynamic mediation with continuous latent factors

## Research question

- **Primary domain.** `mediation`
- **Keywords.** Longitudinal mediation; Continuous latent factors; Individualized indirect effects; Time variation.
- **Question and intended use.** Estimate the population-average joint NIE at time 3 from repeated subject measurements when mediation coefficients vary continuously by subject and time.
- **Behavior under test.** Four mediators contribute a positive population effect while four have individual effects of either sign that cancel in expectation. A single homogeneous pooled regression ignores this structure.

## Study design and data source

- **Motivation and references.** Zhang et al. (2026), [*Individualized Dynamic Mediation Analysis Using Latent Factor Models*](https://doi.org/10.1080/01621459.2026.2641242), *JASA*; [arXiv:2405.17591](https://arxiv.org/abs/2405.17591), equations (4)-(5) and §5.1 (PDF pp.8-10, 19-20). We retain T=5, p=30, A~Uniform[1,2] and the two-factor model. Loadings, time means and independent noise are fixed adaptations; they are not the paper's realized random coefficients.
- **Population and sampling.** Proposed 100 independent subjects, each with five repeated rows (500 table rows). Subject latent factors persist over time. Table columns are subject_id, time, A, M_1 through M_30 and Y (34 columns).

## DAG and identification

- **Variables and causal structure.** Continuous latent U,V affect A→M and M→Y coefficients; time changes the mean of factor 1. Observed A causes mediators and Y; mediators cause Y. Latent factors are independent of A and all errors.
- **DAG edges.** `U -> M, U -> Y, V -> Y, time -> M, time -> Y, A -> M, A -> Y, M -> Y`
- **Structural interpretation.** The coefficients are deterministic functions of U,V,time, and U,V are unobserved.
- **Assumptions.** Consistency, no between-subject interference, exposure positivity over [1,2], and independent mediator/outcome innovations conditional on U,V. Repeated rows are dependent within subjects. The source's latent-factor identification conditions and scientific suitability of a scalar average target need review.

## Variables and data-generating process

- **Variables and observed input.** Methods receive the 34 columns above. U,V, coefficients and counterfactuals are withheld. `subject_id` identifies repeated rows, not an outcome predictor.
- **Draw order and scenarios.** Draw U~N(0,0.15), V~N(0,1) once per subject. At t=1,...,5 draw A~Uniform[1,2] and independent errors. Set mu_t=(0.8,0.9,1,1.1,1.2). Use one fixed scenario; other times do not count as extra DGPs.

### Structural equations

- **Structural parents.** `U -> M, U -> Y, V -> Y, time -> M, time -> Y, A -> M, A -> Y, M -> Y`

```math
f_{1it}=\mu_t+U_i,\quad f_{2it}=V_i,\quad M_{itk}=\alpha_{itk}A_{it}+\delta_{itk},\quad Y_{it}=0.1f_{1it}A_{it}+\sum_{k=1}^{30}\beta_{itk}M_{itk}+\epsilon_{it}.
```

For k=1,...,8, alpha=f1; otherwise alpha=0. For k=1,...,4, beta=f1; for k=5,...,8, beta=f2; otherwise beta=0. Mediator errors are independent N(0,0.4²), outcome errors independent N(0,1). Errors and A are independent of U,V.

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| i,t,k | Subject, time, mediator | 100 subjects, five times, 30 mediators proposed. |
| A,M,Y | Exposure, mediator vector, outcome | Observed in long format. |
| U,V | Continuous latent factors | Independent N(0,0.15) and N(0,1). |
| f1,f2 | Dynamic coefficient factors | mu_t+U and V. |

## Data-generating process and estimand

- **Estimand.** For exposure 1→2 at t=3, `NIE=E[Y(2,M(2))-Y(2,M(1))]=E[sum_k alpha_itk beta_itk]=4 E[f1²]+4 E[f1 f2]=4(1+0.15)=4.6`. The individual contrast for M5-M8 changes sign, even though its population mean is zero.
- **Truth check.** A verifier separately computes all five time-specific expected indirect effects and checks the four same-factor and four cross-factor products. The reference value is exact for this fixed adaptation.

## Benchmark comparison

- **Output and comparator.** Report a scalar population NIE at t=3 and, if available, a 95% interval. Compare a continuous latent-factor mediation method with a pooled homogeneous linear mediation plug-in; individual effect recovery can be an auxiliary diagnostic.
- **Scoring and replication.** Propose 100 independent 500-row (100-subject) tables. Score bias, RMSE, failure rate and interval coverage/length where supported. Report all attempts including failures.

## Materials and access

- **Public materials.** The JASA DOI and arXiv manuscript identify the source model. No source PDF or software is redistributed.
- **Reproduction and protected materials.** A private ZIP contains independent generator, config, schema, truth and verifier. Fixed loadings, error simplification and scalar target are adaptations pending scientific review.
