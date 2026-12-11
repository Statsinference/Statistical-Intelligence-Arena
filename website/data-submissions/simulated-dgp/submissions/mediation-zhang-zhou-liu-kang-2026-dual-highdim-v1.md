# A coordinate natural indirect effect with 400 exposures and 500 mediators

## Research question

- **Primary domain.** mediation
- **Keywords.** High-dimensional exposure; High-dimensional mediator; Sparse pathways; Natural indirect effect; Correlated Gaussian design.
- **Question and intended use.** Estimate the natural indirect effect (NIE) of a one-unit shift in one continuous exposure coordinate through a joint 500-dimensional mediator vector. The full exposure has 400 correlated coordinates, so the benchmark tests whether a method can isolate one sparse mediated path without treating the other coordinates as randomized away.
- **Behavior under test.** Ten exposure-to-mediator coefficients feed five active mediator coordinates; each mediator is reached by one positive and one negative exposure coefficient. Correlation within both high-dimensional vectors can blur a marginal association, while the coordinate NIE remains the structural path product.

## Study design and data source

- **Motivation and references.** Zhang, Zhou, Liu and Kang (2026), [*Statistical Inference for Mediation Models with High Dimensional Exposures and Mediators*](https://doi.org/10.1080/01621459.2026.2621518), JASA. The author accepted manuscript, Section 2.1 equations (1)–(3) and Section 4 Example 1 (physical PDF pp.5–6, 16–17), provides the structural equations and simulation law. Example 1 has n=300, q=400 exposures, p=500 mediators, Gaussian AR(1) covariance with correlation 0.3 for both exposure and mediator noise, and outcome noise N(0,0.5²). The paper randomly selects sparse supports and coefficient signs. **Declared adaptation:** fix one transparent realization of those supports and signs in config.json so every replicate has a registered scalar truth. Retain the paper's coefficient magnitudes and +2/-2 exposure pairs. This is source-inspired, not an exact reproduction of one unpublished author draw.
- **Population and sampling.** Independent subjects. The proposed evaluation has 300 subjects per table, as in the source; the private collector runs a 128-row smoke check. All coefficients are fixed across tables, while the independent subject draws change with seed.

## DAG and identification

- **Variables and causal structure.** Each observed X coordinate is a continuous exposure. A sparse matrix Gamma carries paths from X to the 500 observed mediator coordinates M. Sparse direct coefficients carry X to continuous Y; the active M coordinates also cause Y. Correlated exposure coordinates are generated jointly, but no X coordinate causes another. Mediator errors are correlated with one another but independent of X and the outcome error. The source's two-layer factor adjustment is a method for inference, not an additional latent causal variable generated in its Example 1.
- **DAG edges.** `X -> M, X -> Y, M -> Y`
- **Edge scope.** X and M denote vector blocks; only coordinates with nonzero fixed coefficients carry an edge.
- **Assumptions.** Consistency, no interference, independent subjects, independent exposure and structural disturbances, no hidden mediator-outcome confounding, additive linear outcome, and positivity for the unit contrast in the Gaussian exposure vector. Under these structural assumptions the path product is the coordinate natural indirect effect. Correlation among observed coordinates alone does not invalidate that interpretation.

## Variables and data-generating process

- **Variables and observed input.** The estimator receives X_1 through X_400, M_1 through M_500, and Y: 901 numeric columns, one subject per row. No coefficients, error draws, potential outcomes, or truth values enter the table.
- **Draw order and scenarios.** Draw the Gaussian X vector, independent Gaussian mediator error vector, and independent outcome error; form M and then Y. The sole fixed_example_1 scenario retains q=400 and p=500. Replication changes only n and seed.

### Structural equations

- **Structural parents.** `X -> M, X -> Y, M -> Y`

Let Sigma_X and Sigma_M each have entry 0.3 raised to the absolute distance between coordinate indices. Draw X from N_400(0,Sigma_X), mediator disturbance E_M from N_500(0,Sigma_M), and E_Y from N(0,0.5²), mutually independently. Define

```math
\begin{aligned}
M&=\Gamma^{\mathsf T}X+E_M,\\
Y&=\alpha_0^{\mathsf T}M+\alpha_1^{\mathsf T}X+E_Y.
\end{aligned}
```

The active mediator indices are 17, 103, 219, 337 and 481, with alpha_0 values 0.1, 0.2, 0.3, 0.4 and 0.5. Exposure pairs (11,12), (55,56), (107,108), (211,212) and (355,356) respectively feed those mediators with Gamma values (+2,-2). Ten separate direct X-to-Y coefficients have magnitudes 0.2, 0.4, 0.6, 0.8 and 1. Their fixed positions and signs are recorded in config.json. These indices are our fixed realization of the source's randomized sparse support.

| Symbol | Meaning | Definition or setting |
| --- | --- | --- |
| n, q, p | Subjects, exposure and mediator dimensions | Proposed n=300, q=400, p=500; smoke n=128. |
| X_j | Observed continuous exposure | Joint Gaussian AR(1) covariance, rho=0.3. |
| M_k | Observed continuous mediator | Sparse linear response to X plus independent-of-X Gaussian AR(1) disturbance. |
| Y | Observed continuous outcome | Sparse direct and mediated components plus independent N(0,0.5²) error. |
| Gamma, alpha_0, alpha_1 | Fixed hidden structural coefficients | Sparse supports and values fully disclosed in the private packet config. |

## Data-generating process and estimand

- **Estimand.** NIE_11 is the mean change in Y from replacing the joint mediator vector M(x) by M(x+e_11), with exposure held at x+e_11 in both outcomes and all other X coordinates fixed. This is a +1 continuous exposure contrast, not a binary treatment effect. The structural model yields NIE_11 = (Gamma alpha_0)_11 = 2(0.1) = **0.2 outcome units**. The effect is constant over x, so the population average has the same value.
- **Truth check.** The truth hook computes the sparse path product. A separate verifier constructs the two counterfactual mediator vectors and substitutes them into the outcome equation; direct X-to-Y effects cancel, giving 0.2. With the X_11-to-M_17 path removed the NIE is zero. Both hooks use tolerance 1e-12.

## Benchmark comparison

- **Output and comparator.** Request a point estimate of NIE_11 and a 95% interval if supported. Compare the source's PRIME approach with an oracle-support linear regression reference that knows the active support but receives the same observed table. A naive marginal X_11–Y association is not a valid NIE comparator.
- **Scoring and replication.** Propose 200 independently seeded n=300 tables; report bias and RMSE relative to 0.2, interval coverage and mean length when available, and the fraction of nonfinite or failed estimates. These experiments are proposed, not results of this submission.

## Materials and access

- **Public materials.** The DOI above and the author accepted manuscript. The published paper and author code are not redistributed.
- **Reproduction and protected materials.** The private packet mediation-zhang-zhou-liu-kang-2026-dual-highdim-v1.zip contains independently written generator, config, schema, truth, verification and collector checks. Run the student collector with check --run --n 128 --seed 1729. ZIP and source PDF stay outside the GitHub proposal PR. A named scientific reviewer must still assess source fidelity and similarity to current submissions.
