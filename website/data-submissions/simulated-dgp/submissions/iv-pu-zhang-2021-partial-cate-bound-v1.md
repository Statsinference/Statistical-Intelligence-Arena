# Binary IV and a partially identified conditional treatment effect

## Research question

- **Primary domain.** `iv`
- **Keywords.** Partial identification; Binary outcome; Optimal treatment rule; Balke--Pearl bound.
- **Question and intended use.** Estimate the lower IV identification bound for the conditional treatment effect at a registered baseline profile when a valid binary instrument does not point-identify the effect.
- **Behavior under test.** A method that reports a point-identified CATE from the ordinary IV assumptions overstates what the observed data identify. Estimating eight conditional joint probabilities and taking the sharp lower envelope is the relevant task.

## Study design and data source

- **Motivation and references.** Hongming Pu and Bo Zhang (2021), [*Estimating Optimal Treatment Rules with an Instrumental Variable: A Partial Identification Learning Approach*](https://doi.org/10.1111/rssb.12413), *JRSS-B*. The [author manuscript](https://arxiv.org/abs/2002.02579) v5, §3.1 equations (2)--(3) gives the Balke--Pearl CATE bounds, and §6.3.1 gives the simulation law. The registered scenario uses $`\lambda=\delta=1`$, $`\xi=0`$ and both $`g_1,g_2`$ Model (1), one of the paper's reported settings.
- **Status and provenance.** Independently implemented from the displayed equations. The source writes $`Z\sim\mathrm{Bernoulli}(1/2)`$ in §6.3.1 but indexes bound formulas by $`z=\pm1`$; this packet stores $`Z=0,1`$ and maps the source's $`z=-1`$ label to stored $`Z=0`$. This is a relabeling, not a change in the joint distribution. The printed Eq. (2) has the scale of a 0/1 success-probability contrast even though the text uses $`Y=\pm1`$; this packet multiplies that expression by two to bound the signed-outcome CATE. The original $`n=300,500`$ are experiment sizes; the same population law supports arbitrary $`n`$.
- **Family scope.** One binary-outcome IV partial-identification family; changing the confounding coefficients or baseline evaluation point does not define another mechanism.
- **Population and sampling.** Independent individuals with ten observed independent uniform covariates, an independent randomized IV, one hidden uniform confounder, binary treatment, and binary outcome.

## DAG and identification

- **Variables and causal structure.** $`X_1,X_2`$ and hidden $`U`$ affect treatment and outcome; $`Z`$ affects treatment but has no direct outcome path. $`X_3,\ldots,X_{10}`$ are observed irrelevant covariates in the source law.
- **DAG edges.** `X1 -> A, X2 -> A, X1 -> Y, X2 -> Y, U -> A, U -> Y, Z -> A, A -> Y`
- **Assumptions.** Instrument independence and exclusion, consistency, no interference, and positive instrument cells. These conditions yield bounds on $`E\{Y(1)-Y(-1)\mid X=x\}`$, not a point estimate of that CATE. The true latent-law CATE is used only for a verification check, never as an estimator input.

## Variables and data-generating process

- **Observed input.** $`X_1,\ldots,X_{10},Z,A,Y`$. Treatment and outcome use values $`-1,+1`$; instrument uses $`0,1`$. $`U`$ and potential outcomes are hidden.
- **Draw order.** Draw $`X,U,Z`$ independently, then draw $`A`$ from its conditional Bernoulli law on the $`\{-1,+1\}`$ coding, then draw $`Y`$ conditional on $`A,X,U`$.

### Structural equations

- **Structural parents.** `X1 -> A, X2 -> A, X1 -> Y, X2 -> Y, U -> A, U -> Y, Z -> A, A -> Y`

```math
\begin{aligned}
X_1,\ldots,X_{10},U&\overset{\rm iid}{\sim}\mathrm{Unif}[-1,1],\quad Z\sim\mathrm{Bernoulli}(1/2),\\
P(A=1\mid X,U,Z)&=\mathrm{expit}\{8Z+X_1-7X_2+(1+X_1)U\},\\
P(Y=1\mid A,X,U)&=\mathrm{expit}\{1-X_1+X_2+0.442(1-X_1+X_2+U)A\}.
\end{aligned}
```

The registered profile is $`x^*=(0,0.5,0,\ldots,0)`$. Define $`p_{ya\mid z,x}=P(Y=y,A=a\mid Z=z,X=x)`$ for $`y,a\in\{-1,+1\}`$ and stored $`z\in\{0,1\}`$. $`p`$ integrates the hidden uniform $`U`$ out of the two displayed Bernoulli mechanisms. Source equation (2) is evaluated with its $`z=-1`$ labels replaced by stored $`z=0`$ labels.

```math
\begin{aligned}
L_{\rm paper}(x)=\max\{&p_{-1,-1\mid0,x}+p_{1,1\mid1,x}-1,\\
&p_{-1,-1\mid1,x}+p_{1,1\mid1,x}-1,\\
&p_{1,1\mid0,x}+p_{-1,-1\mid1,x}-1,\\
&p_{-1,-1\mid0,x}+p_{1,1\mid0,x}-1,\\
&2p_{-1,-1\mid0,x}+p_{1,1\mid0,x}+p_{1,-1\mid1,x}+p_{1,1\mid1,x}-2,\\
&p_{-1,-1\mid0,x}+2p_{1,1\mid0,x}+p_{-1,-1\mid1,x}+p_{-1,1\mid1,x}-2,\\
&p_{1,-1\mid0,x}+p_{1,1\mid0,x}+2p_{-1,-1\mid1,x}+p_{1,1\mid1,x}-2,\\
&p_{-1,-1\mid0,x}+p_{-1,1\mid0,x}+p_{-1,-1\mid1,x}+2p_{1,1\mid1,x}-2\}.
\end{aligned}
```

For the stored $`Y\in\{-1,+1\}`$, define $`B=(Y+1)/2`$. Since $`E\{Y(1)-Y(-1)\mid X=x\}=2E\{B(1)-B(-1)\mid X=x\}`$, the registered lower bound is $`L_{\rm signed}(x)=2L_{\rm paper}(x)`$. The paper displays $`L_{\rm paper}`$ as a bound on its signed-outcome CATE; the factor-of-two scale distinction is made explicit here.

| Symbol | Meaning | Setting |
| --- | --- | --- |
| $`X`$ | Observed baseline | Ten independent uniforms; only first two affect the law. |
| $`U`$ | Hidden confounder and effect modifier | Independent Uniform$`[-1,1]`$. |
| $`Z,A,Y`$ | Instrument, treatment, outcome | Binary; $`A,Y`$ use signs. |
| $`L_{\rm signed}(x^*)`$ | Registered scalar | Sharp lower IV bound on the signed-outcome conditional effect at $`x^*`$. |

## Data-generating process and estimand

- **Estimand.** $`\theta=L_{\rm signed}(x^*)=2L_{\rm paper}(x^*)\approx0.353430722844`$, the **lower bound** on $`E\{Y(1)-Y(-1)\mid X=x^*\}`$ for signed $`Y`$, not the latent-law CATE. The source's equation (2) uses only observed conditional joint probabilities; the factor of two converts its displayed 0/1 contrast scale to the stored signed scale. The generator's independent uniform draws are one compatible latent law.
- **Truth check.** Numerically integrate $`U`$ with midpoint quadrature, calculate all eight $`p_{ya\mid z,x^*}`$ probabilities, evaluate the paper's eight expressions and multiply the maximum by two. A second, finer grid checks quadrature stability. The separate structural signed CATE is about $`0.398666347887`$ and exceeds this lower bound.

## Benchmark comparison

- **Output and comparator.** Return a scalar estimate of $`L_{\rm signed}(x^*)`$ by estimating the conditional joint probabilities, applying the source's maximum formula, and doubling it for signed $`Y`$. A naive point-CATE estimator may be shown for context but is not a valid substitute for this target.
- **Scoring and replication.** Compare scalar bias and RMSE over independently generated tables. Conditioning on a single profile in ten observed dimensions is statistically hard at small $`n`$; methods may exploit the source's stated irrelevance of $`X_3,\ldots,X_{10}`$ but must not use the hidden $`U`$ or reference truth.

## Materials and access

- **Public materials.** DOI and author manuscript; no source PDF is redistributed.
- **Reproduction and protected materials.** The independent Python generator and deterministic truth quadrature are in the private ZIP. Scientific review should assess the paper's outcome-scale inconsistency and suitability of a local bound as the project scalar target.
