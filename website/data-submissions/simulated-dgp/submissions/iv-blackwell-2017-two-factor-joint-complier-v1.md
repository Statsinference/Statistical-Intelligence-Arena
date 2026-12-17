# Two randomized encouragements with nine compliance strata

## Research question

- **Primary domain.** `iv`
- **Keywords.** Factorial encouragement; Multiple treatments; Principal strata; Local average joint effect.
- **Question and intended use.** Recover the joint effect of receiving two treatments among individuals who comply with both encouragements.
- **Behavior under test.** A regression with two endogenous treatments and their interaction can misrepresent a joint-complier effect when compliance type modifies potential outcomes.

## Study design and data source

- **Motivation and references.** Matthew Blackwell (2017), [*Instrumental Variable Methods for Conditional Effects and Causal Interaction in Voter Mobilization Experiments*](https://doi.org/10.1080/01621459.2016.1246363), *JASA*, [public journal PDF](https://www.mattblackwell.org/files/papers/joint-iv.pdf), §3 and supplement simulation. The [author replication code](https://doi.org/10.7910/DVN/CUBQSN) `main-simulation.R` supplies the exact nine-type probabilities, effect means, IV assignment and normal noises; downloaded file SHA-256 `54e6fae959a199a325fdf98c28553ad6257b94d36318e82319ce9abbfa01b793`.
- **Status and provenance.** Source simulation with joint-complier probability 0.8. The source sets `true.laje <- 3`; the structural coefficients independently confirm it. As in the author code, each IV assignment vector is separately shuffled with fixed margins: $`\operatorname{round}(0.8n)`$ and $`\operatorname{round}(0.4n)`$ assigned ones. For $`n`$ divisible by five the margins exactly match the source; rounding extends the design to arbitrary $`n`$.
- **Family scope.** One two-encouragement nine-stratum family; compliance probability 0.8 is one of the source's scenarios, not a new mechanism for each probability.
- **Population and sampling.** Subjects have independent latent types and outcome coefficients; two independently shuffled, fixed-margin randomized encouragement vectors create the source's finite-sample assignment design.

## DAG and identification

- **Variables and causal structure.** Each encouragement affects its corresponding received treatment through principal type. Type modifies baseline response, both main treatment effects and the treatment interaction. The two instruments have no direct outcome path.
- **DAG edges.** `Z1 -> D1, Z2 -> D2, Type -> D1, Type -> D2, Type -> Y, D1 -> Y, D2 -> Y`
- **Assumptions.** Random assignment of the two IVs, exclusion, consistency, monotonicity for each treatment, no interference, all four joint IV cells positive and nonzero joint-complier fraction. The source's local-effect interpretation relies on its joint compliance conditions.

## Variables and data-generating process

- **Observed input.** Binary $`Z_1,Z_2,D_1,D_2`$ and continuous $`Y`$. Principal type and random coefficients are hidden.
- **Draw order.** Separately shuffle two fixed-margin IV assignment vectors; draw principal type for each subject, determine received treatments, draw four type-dependent normal coefficients and one standard-normal outcome noise, then form $`Y`$.

### Structural equations

- **Structural parents.** `Z1 -> D1, Z2 -> D2, Type -> D1, Type -> D2, Type -> Y, D1 -> Y, D2 -> Y`

```math
\begin{aligned}
S&\in\{cc,ca,cn,aa,ac,an,nn,nc,na\},\\
P(S=cc)&=0.8,\quad P(S=s)=0.025\quad(s\ne cc),\\
\sum_i Z_{1i}&=\operatorname{round}(0.8n),\quad \sum_i Z_{2i}=\operatorname{round}(0.4n),\quad\text{each vector uniformly shuffled},\\
D_j&=\begin{cases}Z_j,&S_j=c,\\1,&S_j=a,\\0,&S_j=n,\end{cases}\quad j=1,2,\\
\mu_{cc,ca,cn,aa,ac,an,nn,nc,na}&=(1,-0.7,0.1,-0.1,0.2,0.2,-0.4,0.2,0.7),\\
B_0,B_1,B_2,B_{12}\mid S=s&\stackrel{\mathrm{ind}}{\sim}N(\mu_s,1),\qquad\epsilon\sim N(0,1),\\
Y&=B_0+B_1D_1+B_2D_2+B_{12}D_1D_2+\epsilon.
\end{aligned}
```

The letters $`c,a,n`$ mean complier, always-taker and never-taker for each factor. The two assignment vectors are shuffled independently of types and outcomes, but assignment indicators across subjects are dependent because the margins are fixed. The author code draws $`B_0,B_1,B_2,B_{12}`$ independently with **the same type-specific mean**.

| Symbol | Meaning | Setting |
| --- | --- | --- |
| $`Z_1,Z_2`$ | Random IVs | Separately shuffled fixed margins, approximately 0.8 and 0.4. |
| $`D_1,D_2`$ | Treatments received | Type-specific compliance. |
| $`S`$ | Hidden principal type | Nine combinations of $`c,a,n`$. |
| $`B_0,B_1,B_2,B_{12}`$ | Hidden outcome coefficients | Independent type-specific normals. |
| $`Y`$ | Continuous outcome | Main effects plus interaction. |
| $`\theta`$ | Local average joint effect among `cc` | 3. |

## Data-generating process and estimand

- **Estimand.** $`\theta=E\{Y(1,1)-Y(0,0)\mid S=cc\}=E(B_1+B_2+B_{12}\mid S=cc)=3`$. This is the source's LAJE, not a population effect over all types.
- **Truth check.** The three `cc` coefficient means are each 1, giving 3; baseline and noise cancel under intervention. Verification checks all nine type probabilities sum to one, deterministic potential-outcome contrast and seeded replay.

## Benchmark comparison

- **Output and comparator.** Estimate the source LAJE with its joint-IV estimator and compare with the interaction TSLS expression examined in the paper. Participants see only $`Z_1,Z_2,D_1,D_2,Y`$.
- **Scoring and replication.** Bias, RMSE and interval coverage across independently generated datasets. The packet reproduces the source's fixed-margin assignment when $`n`$ is divisible by five; it does not claim to reproduce the paper's estimators.

## Materials and access

- **Public materials.** DOI, public journal PDF and Harvard Dataverse replication package; source code is linked, not redistributed in the ZIP.
- **Reproduction and protected materials.** Independent standard-library generator and analytic truth. Scientific reviewer should verify supplement/published-version correspondence; rounding the assignment counts is the only extension for sample sizes not divisible by five.
