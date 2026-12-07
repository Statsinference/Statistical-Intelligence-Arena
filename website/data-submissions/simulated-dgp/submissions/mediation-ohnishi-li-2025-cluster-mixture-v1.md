# Cluster-class Gaussian-mixture mediation with two cluster-correlated mediators

## Research question

- **Primary domain.** mediation
- **Keywords.** Cluster-randomized trial; Two mediators; Latent cluster classes; Gaussian-mixture outcome; Spillover; Natural indirect effect.
- **Question and intended use.** Estimate the population cluster-average joint natural indirect effect (NIE) when treatment changes every member's two mediators and a latent class changes the cluster's outcome mixture.
- **Behavior under test.** The mediator effect passes through each person's mediator values and cluster mediator averages. A single Gaussian outcome regression misses the class-dependent mixture law, although treatment is randomized by cluster.

## Study design and data source

- **Motivation and references.** Ohnishi and Li (2025), [*A Bayesian Nonparametric Approach to Mediation and Spillover Effects with Multiple Mediators in Cluster-Randomized Trials*](https://doi.org/10.1080/01621459.2025.2544366), JASA; [author manuscript](https://arxiv.org/abs/2411.03489), Supplement F.1–F.3.3, PDF pp.82–85. This is **baseline Scenario 2**. Main already includes `mediation-ohnishi-li-2026-cluster-spillover-v1`, which uses Scenario 1: a single Gaussian outcome with a cluster random intercept. Here a three-class latent cluster variable selects one of three multi-component Gaussian outcome mixtures. The baseline and mediator law are shared; the outcome law and its NIE are materially different. The fixed-width cluster-row encoding and analytic NIE are declared adaptations.
- **Population and sampling.** Independent clusters, with N uniform on integers 20–60. Proposed n=100 clusters per table, as in the source. The local collector smoke check used n=128 clusters; n is never the number of people.

## DAG and identification

- **Variables and causal structure.** Cluster size N affects cluster covariate V, member covariates X, mediators M and outcomes Y. Treatment A is randomized by cluster and causes both mediators and Y. The two mediator vectors affect Y through each person's values and their cluster averages. A latent cluster class G causes Y only. Mediator disturbances are correlated within a cluster but independent of outcome-mixture draws.
- **DAG edges.** `N -> V, N -> M, N -> Y, V -> X, V -> M, V -> Y, X -> M, X -> Y, A -> M, A -> Y, M -> Y, G -> Y`
- **Edge scope.** M denotes both mediator vectors for all cluster members; M→Y includes own-member and cluster-average paths. G is one hidden draw per cluster and has no treatment parent. X denotes the two observed member covariates. The source's Gaussian correlations within the M block do not create M→M arrows.
- **Assumptions.** Cluster randomization, consistency, no interference between clusters, well-defined cluster-level mediator interventions, independent cluster draws and the source's mediation identification assumptions. The registered NIE is a generator-defined truth; the collector check does not prove nonparametric identification.

## Variables and data-generating process

- **Variables and observed input.** Each independent cluster is one fixed-width row: N,V,A plus 60 slots of `present_j,X1_j,X2_j,M1_j,M2_j,Y_j`, totaling 363 observed numeric columns. Absent slots are zero-padded and masked, never treated as people. G and the outcome-mixture component are hidden.
- **Draw order and scenarios.** Draw N,V,A and cluster class G; draw member X; generate correlated observed-arm mediator vectors; compute the two cluster mediator averages; draw each present person's outcome mixture component and Gaussian outcome. The only scenario is source baseline Scenario 2.

### Structural equations

- **Structural parents.** `N -> V, N -> M, N -> Y, V -> X, V -> M, V -> Y, X -> M, X -> Y, A -> M, A -> Y, M -> Y, G -> Y`

With independent cluster-level N,V,A,G, the source sets N~DiscreteUniform(20,60), V|N~N(3N/50,1), A~Bernoulli(0.5), G~Categorical(0.2,0.3,0.5). For each present member j, X1_j|V~N(-V,4), X2_j~N(0,1), and

```math
\begin{aligned}
\mu_{1j}(A)&=1.5\{-2+2A+(0.5+0.5A)N/50+0.5X_{1j}-0.5X_{2j}+0.5V\},\\
\mu_{2j}(A)&=-\mu_{1j}(A),\qquad M_{kj}=\mu_{kj}(A)+\epsilon_{kj}.
\end{aligned}
```

The observed-arm mediator errors have unit variance, same-type between-member covariance 0.1, within-member cross-type covariance 0.05, and zero cross-type between-member covariance. Let bar M_k denote the present-member cluster mean. The eight source outcome locations are

```math
\begin{aligned}
\theta_1&=1+A+(0.5+0.5A)N/50+0.5\bar M_1-0.5\bar M_2+M_{1j}-M_{2j}+0.5X_{1j}-0.5X_{2j}+0.5V,\\
\theta_2&=-1-A-(0.5+0.5A)N/50-0.5\bar M_1+0.5\bar M_2-M_{1j}+M_{2j}-0.5X_{1j}-0.5X_{2j}+0.5V,\\
\theta_3&=1+A+(0.3+0.3A)N/50+0.3\bar M_1-0.3\bar M_2+M_{1j}-M_{2j}+0.3X_{1j}-0.3X_{2j}+0.3V,\\
\theta_4&=-1-A-(0.3+0.3A)N/50-0.3\bar M_1+0.3\bar M_2-M_{1j}+M_{2j}-0.3X_{1j}-0.3X_{2j}+0.3V,\\
(\theta_5,\theta_6,\theta_7,\theta_8)&=-1.5(\theta_1,\theta_2,\theta_3,\theta_4).
\end{aligned}
```

Conditional on G, Y_j is a Gaussian mixture. For G=1 the weights are (0.5,0.5), locations (theta1,theta2), SDs (2,1); for G=2, weights (0.5,0.25,0.25), locations (theta3,theta4,theta5), SDs (0.5,2,1.5); for G=3, the same weights, locations (theta6,theta7,theta8), SDs (1.5,1,2). No Scenario 1 cluster random intercept is used.

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| N,V,A,G | Cluster size, covariate, treatment, hidden class | N uniform 20–60; V given N normal; A randomized; G class probabilities (0.2,0.3,0.5). |
| X1_j,X2_j | Member covariates | Source conditional Gaussian draws. |
| M1_j,M2_j,bar M1,bar M2 | Two mediators and their cluster means | Source Gaussian mean and observed-arm covariance. |
| theta1,...,theta8 | Component locations | Source Supplement F.3.2 formulas above. |
| Y_j | Continuous outcome | Class-specific Gaussian mixture, not a single Gaussian. |
| epsilon1_j,epsilon2_j | Mediator innovations | Correlated within clusters as specified above. |

## Data-generating process and estimand

- **Estimand.** `NIE_C=E[N^{-1}sum_j{Y_j(1,M(1))-Y_j(1,M(0))}]`, holding the whole cluster's treatment at 1 and its latent class G fixed across worlds. Both mediator vectors of all members change. For size N, each M1 shifts by `d(N)=1.5(2+0.5N/50)` and each M2 by `-d(N)`. The three class-specific mixture-mean contrasts are `0`, `-0.475d(N)` and `2.25d(N)`. With E[N]=40 and class probabilities (0.2,0.3,0.5), **NIE_C=3.537 outcome units**.
- **Truth check.** The truth hook uses the analytic class-weighted path contrast. An independent verifier substitutes both mediator worlds into all eight theta locations, computes each mixture mean and enumerates all 41 cluster sizes; it returns 3.537. Collector replay, schema, truth and verifier checks pass at n=128, seed 1729. The paper uses large Monte Carlo for its complete estimand set; this exact value is derived for the stated contrast.

## Benchmark comparison

- **Output and comparator.** Request a cluster-average joint NIE point estimate and 95% interval where supported. Compare methods that accommodate clustered mediators and outcome mixtures with an oracle-mixture reference. The merged Scenario 1 proposal has the same mediator law but a single Gaussian outcome with a shared random intercept and a different NIE, so this proposal tests a distinct outcome mechanism.
- **Scoring and replication.** Propose 200 independently seeded tables of 100 clusters, reporting bias, RMSE, interval coverage and length where available, plus failures over all attempts. These are proposed evaluations, not completed results.

## Materials and access

- **Public materials.** DOI and author manuscript above; no article PDF or author code is redistributed.
- **Reproduction and protected materials.** Private candidate ZIP `mediation-ohnishi-li-2025-cluster-mixture-v1.zip` contains independent generator, fixed settings, schema, analytic truth, verifier and successful collector check. Scientific source fidelity and distinctness remain for maintainer review.
