# Functional mediation with mediator–outcome confounding

## Research question

- **Primary domain.** `mediation`
- **Keywords.** Functional mediator; Natural indirect effect; Time course; Mediator-outcome confounding; IV.
- **Question and intended use.** Estimate the population NIE of a randomized binary treatment through a 60-point functional mediator in a fixed adaptation of Lindquist's Simulation 6.
- **Behavior under test.** The mediated signal is localized in time. The mediator disturbance also enters the outcome disturbance over the active window, deliberately violating mediator–outcome ignorability; the source uses an IV argument for its functional coefficient.

## Study design and data source

- **Motivation and references.** Lindquist (2012), [*Functional Causal Mediation Analysis With an Application to Brain Connectivity*](https://doi.org/10.1080/01621459.2012.695640), *JASA* 107(500), 1297–1309; [author manuscript](https://www.ida.liu.se/divisions/stima/seminarier/Papers/fSEM_JASA_Final.pdf), §2.1–2.2 and §5 Simulation 6 (manuscript PDF pp. 10–14, 30). The source gives 20 subjects and a 60-point grid, a localized hemodynamic response $`h(t)`$, and the stated error-dependence pattern. Its $`h(t)`$ is supplied graphically rather than by a shareable analytic formula; we fix a smooth sine-squared pulse and use iid Bernoulli assignment rather than exactly balanced 10/10. This is an explicit adaptation, not an exact reproduction of author tables.
- **Population and sampling.** Independent subjects; proposed 20 subjects per table, with columns A, $`M_1,\ldots,M_{60}`$, Y. Each subject has a correlated time course because its scalar factor or potential-mediator error enters multiple equations.

## DAG and identification

- **Variables and causal structure.** A is randomized treatment; M is a 60-point observed functional mediator; Y is scalar outcome. E denotes an unobserved mediator innovation that also affects Y.
- **DAG edges.** `A -> M, M -> Y, E -> M, E -> Y`
- **Assumptions.** Consistency, no interference, positivity of treatment assignment. The mediator disturbance also enters the outcome disturbance over the active window, deliberately violating mediator–outcome ignorability; the source uses an IV argument for its functional coefficient. The synthetic structural model defines nested potential outcomes even where standard observed-data identification fails.

## Variables and data-generating process

- **Variables and observed input.** Methods receive A, $`M_1,\ldots,M_{60}`$ and Y. Factor, disturbances, potential outcomes and truth are withheld. A and Y are scalar; $`M_j`$ samples the trajectory at $`t_j=(j-0.5)/60`$ for $`j=1,\ldots,60`$.
- **Draw order and scenarios.** For each subject draw $`A\sim\mathrm{Bernoulli}(0.5)`$, then two independent potential mediator error vectors and use the vector selected by A, then Y. One fixed mechanism; changing sample size or grid seed does not add DGPs.

### Structural equations

- **Structural parents.** `A -> M, M -> Y, E -> M, E -> Y`

```math
t_j=(j-1/2)/60,\quad h_j=\begin{cases}\sin^2(3\pi(t_j-1/3)),&1/3 \lt t_j \lt 2/3,\\0,&\text{otherwise}.\end{cases}
```

```math
M_{ij}(a)=a h_j+\epsilon_{ij}(a),\quad Y_i(a,m)=\frac1{60}\sum_{j=21}^{30}\{m_j+\epsilon_{ij}(a)\}+\eta_i^*.
```

For each $`a\in\{0,1\}`$, $`\epsilon_{ij}(a)`$ are mutually independent standard normal; $`\eta_i^*\sim N(0,1)`$ is independent. The same $`\epsilon_{ij}(a)`$ enters $`M(a)`$ and $`Y(a,m)`$, creating the intentional unobserved mediator–outcome confounding. The causal Y equation has no direct A coefficient in this Simulation 6 adaptation.

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| $`i,j,t_j`$ | Subject, time index, time | Independent $`i`$; $`j=1,\ldots,60`$; $`t_j=(j-0.5)/60`$. |
| $`A`$ | Binary treatment | $`\mathrm{Bernoulli}(0.5)`$, independent of all errors. |
| $`M_j,Y`$ | Mediator sample and scalar outcome | Observed; potential outcomes above. |
| $`h_j`$ | Fixed response pulse | Sine-squared function on $`(1/3,2/3)`$, zero otherwise; adaptation of source HRF curve. |
| $`\epsilon_{ij}(a)`$, $`\eta_i^*`$ | Disturbances | Independent standard normal potential-mediator and residual errors; $`\epsilon`$ appears in both M and Y. |

## Data-generating process and estimand

- **Estimand.** NIE. $`E\{Y(1,M(1))-Y(1,M(0))\}=60^{-1}\sum_{j:t_j\in[1/3,1/2]}h_j=1/12`$ outcome units. The nested outcome treatment stays at 1; only the complete mediator trajectory changes from $`A=0`$ to $`A=1`$. The same unit-level $`\epsilon(1)`$ in both nested outcomes cancels despite confounding.
- **Truth check.** The specified grid gives an exact discrete sine-squared sum of 1/12. An independent verifier evaluates the paired counterfactual contrast, checks the pulse support and compares with `truth.py`.

## Benchmark comparison

- **Output and comparator.** A scalar integrated NIE and, if available, 95% interval. Compare a functional mediation method with a predeclared discrete time-course plug-in baseline; the latter is deliberately biased by mediator–outcome confounding.
- **Scoring and replication.** Propose 200 independent 20-subject tables; report bias, RMSE, failure rate, and interval coverage/length when available. All attempted tables enter the failure denominator. No estimator simulation has yet been run.

## Materials and access

- **Public materials.** DOI and author manuscript above. No author PDF/code is redistributed in the review ZIP.
- **Reproduction and protected materials.** Independently written ZIP includes fixed config, 60-point generator, schema, analytic truth and verifier. Review must confirm that Simulations 4 and 6 are scientifically distinct despite sharing one paper, and accept the fixed pulse adaptation.
