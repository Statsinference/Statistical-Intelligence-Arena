# Multi-trial CACE with study-arm incomplete treatment receipt

## Research question

- **Primary domain.** `iv`
- **Keywords.** Randomized assignment instrument; Principal strata; Binary outcome; Incomplete compliance; Meta-analysis CACE.
- **Question and intended use.** Estimate the across-trial complier average causal effect (CACE) when some trial arms publish outcomes but omit treatment-receipt status. The assignment is the instrument, and the outcome remains observed in every arm.
- **Behavior under test.** Coding missing receipts as untreated biases uptake contrasts. A method must combine the five fully reporting trials with outcome margins from the remaining trial arms while respecting principal strata and the receipt-observation indicator.

## Study design and data source

- **Motivation and references.** Zhou, Hodges and Chu (2021), [*A Bayesian Hierarchical CACE Model Accounting for Incomplete Noncompliance With Application to a Meta-analysis of Epidural Analgesia on Cesarean Section*](https://doi.org/10.1080/01621459.2021.1900859), *JASA* 116(536), 1700–1712. The [PMC author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC8901124/) §§3.1.3, 3.2.1–3.2.2 and 5.1, Table 5 MCAR/None row specify the selected 20-trial fixed-effects simulation, all six coefficients, arm-level compliance reporting and the rounded CACE −0.38. This reconstruction interprets the 1:1 randomization ratio as independent Bernoulli(0.5) assignment. It releases individual rows rather than the paper's outcome-by-receipt count tables; for an unreported arm, every row retains its outcome but masks receipt with an indicator and finite zero placeholder. These are explicit interface and randomization interpretations, not claims of reproducing the paper's estimator results.
- **Population and sampling.** Twenty independent trials with 350 persons each in the source-sized table ($`n=7000`$). Individuals have independent random assignment, principal type and outcome draws conditional on the fixed trial labels. The 128-row collector smoke run distributes rows over the same 20 labels solely to check the interface; it is not a second scientific scenario.

## DAG and identification

- **Variables and causal structure.** Study and randomized assignment jointly determine whether receipt is reported. Latent principal type and assignment determine actual receipt; type and actual receipt determine binary outcome. The observed receipt column is a deterministic release of actual receipt when its indicator is one, and a placeholder otherwise.
- **DAG edges.** `Study -> R_A, Z -> R_A, Z -> A, Type -> A, Type -> Y, A -> Y, R_A -> Aobs, A -> Aobs`
- **Assumptions.** Assignment is independent of latent type and potential outcomes within each trial; exclusion, consistency, monotone receipt and no interference hold. Complier probability and both assignment arms are positive. The paper calls the fixed, prespecified study-arm reporting pattern MCAR; availability depends on observed Study and Z but not on latent type or Y. No between-trial random effects are included in this selected source scenario.

## Variables and data-generating process

- **Variables and observed input.** The numeric table contains `study_id` (Study, 1–20), `Z` (randomized instrument), `R_A` (receipt observed indicator), `A_obs` (actual receipt only if `R_A=1`; otherwise zero placeholder), and `Y` (binary outcome). Hidden Type and actual A are never exported. The zero placeholder is not an untreated observation.
- **Draw order and scenarios.** Fixed study labels allocate 350 rows each when $`n=7000`$. Independently draw Z, Type and a Bernoulli outcome using the displayed type-specific risk. Apply the prespecified study-arm receipt mask last. One scenario is included: the paper's MCAR, no-random-effects simulation. The six coefficients stay fixed across replicate tables.

### Structural equations

- **Structural parents.** `Study -> R_A, Z -> R_A, Z -> A, Type -> A, Type -> Y, A -> Y, R_A -> Aobs, A -> Aobs`

```math
\begin{aligned}
&\alpha_n=-0.4,\quad\alpha_a=-0.6,\quad\alpha_s=0.5,\quad\alpha_b=-0.5,\quad\alpha_u=-0.5,\quad\alpha_v=0.5,\\
&P(\mathrm{Type}=N,A,C)=\frac{(e^{\alpha_n},e^{\alpha_a},1)}{1+e^{\alpha_n}+e^{\alpha_a}},\qquad Z\sim\mathrm{Bernoulli}(0.5),\\
&A=0\ (\mathrm{Type}=N),\qquad A=1\ (\mathrm{Type}=A),\qquad A=Z\ (\mathrm{Type}=C).
\end{aligned}
```

```math
\begin{aligned}
P(Y=1\mid\mathrm{Type},Z)&=
\begin{cases}
\mathrm{expit}(\alpha_s),&\mathrm{Type}=N,\\
\mathrm{expit}(\alpha_b),&\mathrm{Type}=A,\\
\Phi(\alpha_u),&\mathrm{Type}=C,\ Z=1,\\
\Phi(\alpha_v),&\mathrm{Type}=C,\ Z=0;
\end{cases}\\
R_A&=1-1\{(Z=0\ \&\ \mathrm{Study}\in\{1,\ldots,10\})\ \mathrm{or}\ (Z=1\ \&\ \mathrm{Study}\in\{6,\ldots,15\})\},\\
A_{\mathrm{obs}}&=R_A A,\quad\text{with }A_{\mathrm{obs}}=0\text{ interpreted only as a placeholder if }R_A=0.
\end{aligned}
```

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| $`\mathrm{Study},n`$ | Trial label and total sample | Labels 1–20; source-sized $`n=7000`$ with 350 per trial. |
| $`Z`$ | Randomized binary instrument | Independent Bernoulli(0.5) reconstruction of 1:1 assignment. |
| $`\mathrm{Type}=N,A,C`$ | Hidden principal class | Never-taker, always-taker, complier; softmax probabilities about 0.302, 0.247, 0.451. |
| $`A,R_A,A_{\mathrm{obs}}`$ | Actual receipt, availability, released receipt | Only $`R_A,A_{\mathrm{obs}}`$ are exported; zero is a placeholder where $`R_A=0`$. |
| $`Y`$ | Binary outcome | Always released, with type- and receipt-specific risk. |
| $`\Phi,\mathrm{expit}`$ | Standard normal CDF and logistic inverse | Different links for complier and noncomplier outcome risks, as in source. |

## Data-generating process and estimand

- **Estimand.** $`\theta_{\mathrm{CACE}}=E\{Y(1)-Y(0)\mid\mathrm{Type}=C\}`$ averaged over the 20 trials. In this fixed-effects scenario all trials share the same value; the effect is a risk difference on the binary-outcome scale.
- **Truth check.** $`\theta_{\mathrm{CACE}}=\Phi(-0.5)-\Phi(0.5)=-0.3829249225480261`$, which rounds to the source's −0.38. Independently, $`E(Y\mid Z=1)-E(Y\mid Z=0)=p_C\theta_{\mathrm{CACE}}`$ and $`E(A\mid Z=1)-E(A\mid Z=0)=p_C`$, so the full-data population Wald ratio is the same scalar. This identity checks the simulator's hidden full-data law; hidden A is not supplied to an estimator where receipt is unreported.

## Benchmark comparison

- **Output and comparator.** Return a point estimate of CACE and, if supported, an interval. The paper compares a hierarchical model using all trial arms against complete-case trial selection. The benchmark should preserve the indicator and use `A_obs` only when `R_A=1`; an ordinary Wald calculation on all `A_obs` values is invalid.
- **Scoring and replication.** Source-sized proposed run: independently seeded $`n=7000`$ tables, scored against −0.3829249225480261 by bias and RMSE, plus coverage when an interval is returned. The local collector runs $`n=128`$ for format and reproducibility checks. This contribution does not implement or claim to reproduce the article's MCMC estimator.

## Materials and access

- **Public materials.** DOI and openly readable PMC author manuscript above. The paper's empirical epidural meta-analysis data are not used or redistributed.
- **Reproduction and protected materials.** A private collector ZIP contains the independent Python generator, fixed settings, analytic truth, verifier and check report. The source article and supplement are linked, not packaged. Scientific review of the source-version mapping and arm-level release representation remains required before benchmark acceptance.
