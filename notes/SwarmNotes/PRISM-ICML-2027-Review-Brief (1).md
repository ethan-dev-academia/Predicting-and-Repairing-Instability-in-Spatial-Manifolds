# PRISM — Predicting Reasoning Instability from Causal Response Dependencies

**Ethan Yip | ICML 2027 research proposal | Revised December 25, 2026**

*For independent human and agent review. This revision corrects the instability estimator, adds a matched behavioral transport baseline, and requires full-site recovery before localization. All proposed findings are hypotheses; no model experiments have been completed in support of them.*

## 1. Research question and hypothesis

> Can we predict which meaning-preserving changes will destabilize a language model's reasoning, and which downstream computations will be affected, from measurements of its internal causal responses?

PRISM began with attempts to geometrically separate reasoning states in transformer activations. Those experiments motivated a shift in the scientific question. Activation similarity and sparse representations do not establish that models implement the same computation, or that a change of representation marks the loss of a computational dependency.

We now study how a proposed internal computation responds to perturbations. The simplest useful setting is a model establishing several intermediate values before it knows which downstream operation it will be asked to perform.

**Central hypothesis.** A causally validated representation of intermediate computational variables can preserve information about their *joint susceptibility* to wording changes. This information may transfer between reasoning problems and predict the responses of downstream consumers that were excluded from the measurement and calibration procedures.

Three claims are necessary:

| Contribution | Question | Required evidence |
|---|---|---|
| C1 — Formalization | What does an intermediate computational abstraction tell us about instability? | A precise relationship between matched computational responses and prediction error. |
| C2 — Mechanistic discovery | Is naturally occurring susceptibility associated with localized, causally accessible computational representations? | Validated interventions reproduce operation-specific response changes in real model executions. |
| C3 — Prediction | Do these measurements transfer to unseen problems and downstream operations? | Intervention-based predictions of natural instability outperform strong alternatives on independent data. |

The ICML paper focuses on discovery and prediction. Mechanistic repair, unrestricted reasoning, and safety-critical deployment remain capstone objectives. A single-execution monitor is optional and should follow successful transfer, rather than being a prerequisite.

## 2. Why the problem is interesting

Consider two hypothetical reasoning systems whose three intermediate Boolean computations each have a 10% error probability. Their local reliabilities are identical.

| Downstream success criterion | Independent errors | Perfectly coupled errors |
|---|---:|---:|
| All three intermediate values correct | 72.9% | 90.0% |
| Majority correct | 97.2% | 90.0% |

The relative reliability reverses when the downstream operation changes. Knowing individual susceptibilities is insufficient. How the errors depend on each other, and how the operation composes them, can matter.

But even the whole joint distribution is insufficient to explain *which rendering* causes a failure. Consider six equivalent renderings.

| Rendering | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Actual model | 0 | 0 | 0 | 1 | 1 | 1 |
| Abstraction A | 0 | 0 | 0 | 1 | 1 | 1 |
| Abstraction B | 0 | 1 | 0 | 1 | 0 | 1 |

Under a uniform population over these six renderings, all three rows have instability 0.5. Yet A reproduces every output, while B agrees on only four of six renderings.

This motivates the revised focus on **matched perturbation responses**. A useful abstraction should explain the particular changes that occur and predict their effects on unseen computations. Aggregate prediction remains a central evaluation target.

These examples establish mathematical motivation. Neither is evidence about the actual organization of a language model.

## 3. C1 — Formalizing the prediction problem

Let \(z\) be a reasoning program with fixed semantics and \(u\sim\nu_z\) a presentation. The rendering function \(R(z,u)\) produces a prefix establishing three Boolean intermediate variables. A downstream query specifying a known Boolean function \(g\) is revealed after the prefix.

For a frozen model with deterministic decoding, denote the actual answer by \(Y_g(z,u)\in\{0,1\}\). Use constrained binary answer selection from the two allowed tokens (with the winning token under fixed argmax); tie handling and tokenization are fixed in advance. This defines the initial task and avoids silently dropping malformed answers. Unconstrained generation can be evaluated separately.

For fixed \(z,g\), define

$$
q_g=\Pr_{u\sim\nu_z}[Y_g(u)=1],\qquad
\mathcal I_g=\Pr_{u,u'\overset{\mathrm{iid}}{\sim}\nu_z}[Y_g(u)\ne Y_g(u')]
=2q_g(1-q_g).
$$

For multivalued answers, use \(\mathcal I=1-\sum_y p(y)^2\). Instability is distinct from accuracy; a consistently wrong model can have zero instability. All claims are relative to the specified rendering distribution.

### 3.1 Matched computational abstraction

Let \(X(u)\in\{0,1\}^3\) be the vector of measured model-computed intermediate values for rendering \(u\). Initially, construct it by forking a common prefix into three independent variable queries. This is an operational response vector, with no assumption that a single physical storage location realizes it.

The proposed abstraction predicts

$$
\widetilde Y_g(u)=g(X(u)).
$$

Define its matched error rate

$$
\epsilon_g=\Pr_u[Y_g(u)\ne\widetilde Y_g(u)].
$$

For independent renderings \(u,u'\), define actual and predicted flip indicators,

$$
D_g=Y_g(u)\oplus Y_g(u'),\qquad
\widetilde D_g=\widetilde Y_g(u)\oplus\widetilde Y_g(u').
$$

Let \(E_g(u)=Y_g(u)\oplus\widetilde Y_g(u)\). Then the identity

$$
D_g\oplus\widetilde D_g=E_g(u)\oplus E_g(u')
$$

implies

$$
\boxed{|\mathcal I_g-\widetilde{\mathcal I}_g|
\leq\Pr(D_g\ne\widetilde D_g)=2\epsilon_g(1-\epsilon_g).}
$$

This elementary result connects matched abstraction error to errors in instability estimates. It holds for the defined binary outputs and iid pair sampling. The reverse inference does not hold. Correctly estimating aggregate instability does not guarantee accurate matched prediction.

The bound also has a symmetry: an abstraction that always predicts the complement has zero flip discrepancy. Measure output agreement, flip prediction and accuracy separately. The identity is supporting theory rather than a priority claim.

### 3.2 Why matched agreement alone is insufficient

A useful diagnostic is the difference between matched and independently shuffled agreement,

$$
M_g=\Pr[Y_g(u)=g(X(u))]
-\Pr[Y_g(u)=g(X(u'))].
$$

For binary responses, \(M_g=2\operatorname{Cov}(Y_g(u),g(X(u)))\). Positive matched advantage indicates response association across renderings. It can arise from a common input, difficulty factor, or deterministic recomputation. It does not establish causal reuse or physically shared storage. Compute within-family shuffled controls and qualify the result using interventions.

### 3.3 Why joint information matters

Let \(p\) be the response distribution of \(X\). Under faithful evaluation of a shared abstraction,

$$
\widetilde q_g=\sum_x g(x)p(x).
$$

For three bits, the first- and second-order moments leave one unresolved parameter \(t=\mathbb E[X_1X_2X_3]\). Thus

$$
\widetilde q_g=b_g+c_gt,
$$

where \(b_g\) depends on the lower-order moments and \(c_g\) is the third-order Boolean discrete derivative (see Appendix A).

| Operation | \(c_g\) |
|---|---:|
| A single variable or a two-variable operation | 0 |
| Three-way AND | +1 |
| Three-way OR | +1 |
| Majority | −2 |
| XOR | +4 |
| XNOR | −4 |

For feasible changes holding lower-order moments fixed, \(\Delta\widetilde q_g=c_g\Delta t\). When the lower-order moments change, use the complete prediction \(\Delta b_g+c_g\Delta t\). The coefficients govern changes in answer probabilities, not proportional changes in instability.

This gives a function-specific prediction to test against actual model outputs. Standard partial-identification bounds quantify what can be inferred from moments alone. The experiment must establish whether the proposed abstraction really predicts model behavior.

## 4. C2 — Can we localize naturally occurring instability?

### 4.1 Operational system and intervention site

Generate controlled programs defining three Boolean values from premises through a computation graph. Vary truth triples, upstream dependence (shared or independent inputs), and depth. Select a nontrivial depth range in the pilot. Reserve entire program families and operation compositions for confirmation.

Every rendering has the same prescribed semantic meaning and ends with a common delimiter. No downstream operation is present before this delimiter. Fork the prefix at this boundary, independently append the single-variable readout or downstream query, and record a binary decision.

At a selected transformer layer \(\ell\), let

$$
h(z,u)\in\mathbb R^d
$$

be the residual stream entering the block at the final delimiter token. This is a concrete intervention location, not the entire computational state.

For any edit to this vector, hold the earlier prefix fixed and rerun the delimiter from that block onward, updating its subsequent cached keys and values before processing any continuation. Each fork begins with the same edited prefix cache. Do not simply replace a final activation while leaving inconsistent downstream cache entries in place.

### 4.2 First gate — Can this site transmit natural perturbation effects?

Downstream queries may attend directly to premise tokens and recompute intermediate values, bypassing the delimiter. Before fitting a subspace, test the **full-site replacement** on training and validation families. For matched natural renderings \(u_a,u_b\), replace the entire reference vector \(h(z,u_a)\) with \(h(z,u_b)\) at the candidate site, recompute the affected cache, and evaluate real downstream queries. Compare its signed responses with those of the actual natural rendering.

Prespecify the following proposed validation gate before running the pilot: recover at least 50% of the natural output flips while inducing flips on at most 10% of naturally unchanged outputs. Require at least 30 natural flip cases across at least 10 validation program families, and report family-level uncertainty. These are feasibility thresholds, not a statistical certificate of sufficiency. If flips are too rare, the site is unevaluable rather than validated.

If the delimiter fails, search other layers or prespecified semantically aligned prefix positions on training data, with explicit token correspondence and correct suffix/cache recomputation. Freeze the selected site and require the gate to hold on fresh validation families before learning or interpreting a projected edit. If no site passes, stop the localization/activation-transport branch and report the behavioral investigation separately. Repeat the full-site check on confirmatory families without tuning on them.

Passing this gate shows that the site can transmit a meaningful subset of natural response changes under the tested intervention. It does not prove that all relevant information passes through that site.

### 4.3 Identify a candidate causal subspace

Use training-only semantic interchange experiments. Generate matched donors that change the intended Boolean intermediate from 0 to 1 or vice versa while preserving unrelated intermediate values. Fit a low-dimensional orthogonal alignment whose targeted swaps reproduce the intended counterfactual single-variable answers and preserve unaffected variables. Use the site and layer selected by the full-site gate. Choose rank and training hyperparameters on validation programs; freeze them before confirmation. Denote the projection onto the span of the candidate variable subspaces by \(P\).

The acceptance requirement is target-specific causal transfer on held-out training/validation programs. Compare against no-change donors and random subspaces with matched rank and edit norm. Decode held-out variables and test the preservation of unrelated variables. If no alignment passes the predefined validation checks, withdraw claims about localization and report the behavioral study separately.

This operationalizes causal selectivity. Activation sparsity, semantic monosemanticity and causal modularity are distinct properties. An SAE or any other dictionary method is unnecessary for the main experiment.

### 4.4 Experiment A — Same-problem paired displacement

Take a reference rendering \(u_a\) and an independent, meaning-preserving rendering \(u_b\) of the same program. Measure

$$
\Delta h=h(z,u_b)-h(z,u_a).
$$

This displacement is observed under real prompt variation. At the reference checkpoint, form four conditions:

| Condition | Delimiter activation |
|---|---|
| Reference | \(h_a\) |
| Candidate subspace | \(h_a+P\Delta h\) |
| Complement | \(h_a+(I-P)\Delta h\) |
| Full displacement at this site | \(h_a+\Delta h\) |

Fork each state into the three readout queries and into multiple actual downstream queries. Also run the full natural rendering \(u_b\) with its own cache.

For each operation define the signed natural response \(s_g=Y_g(u_b)-Y_g(u_a)\), with values −1, 0 or +1. In the projected condition define \(s_g^P=Y_g(h_a+P\Delta h)-Y_g(u_a)\), where the output is computed by the model using the modified cache.

The substantive test is whether the causally identified subspace reproduces the actual signed responses to the matched natural perturbation, including the operations that remain unchanged. Compare the projected condition with the complement, full-site edit, random projection and a no-edit forecast. Report directional accuracy, recall on actual flips, false-flip rate, and response discrepancy. A constant no-change prediction may score well on stable tasks; report performance conditional on natural flips as a diagnostic as well as overall error.

A two-by-two factorial interaction on binary output is

$$
J_g=Y_g(h_a+\Delta h)-Y_g(h_a+P\Delta h)
-Y_g(h_a+(I-P)\Delta h)+Y_g(h_a).
$$

Its average and distribution can test whether effects of the two activation components combine additively under these specific interventions. A nonzero interaction can reflect downstream nonlinearities, redundant influences, or artifacts of the intervention. It is not proof of a particular neural mechanism.

**Interpretation.** Successful projection transfer provides causal evidence that the selected internal component controls some of the observed response changes. The full-site recovery gate must already have passed on validation families. If its recovery does not replicate on the confirmatory families, the premise of localization fails in that population. The natural rendering changes other token representations and caches too. This test cannot identify a unique implementation or demonstrate that other components are irrelevant.

Experiment A uses an activation from the target paraphrase. It is a diagnostic experiment; its scores are not blind prediction scores.

## 5. C3 — Can the dependence structure predict unseen instability?

### 5.1 Experiment B — A frozen training displacement bank

The essential prediction experiment must not use activations or answers from the test program's evaluation paraphrases.

Use a finite library of semantically verified rendering templates \(v\), with a canonical reference template \(u_0\). Specify a distribution \(\nu\) over the templates in advance. In the main experiment, fresh program families are held out while template identities are known; transferring to entirely new template types is a secondary experiment.

Build a nuisance-displacement bank on training program families. Each donor program is recorded as a complete bundle indexed by template identity,

$$
\mathcal B=\left\{\left(z_i,\left\{\delta_i(v)\right\}_{v\in\mathcal V}\right):z_i\in\mathrm{Train}\right\},\qquad
\delta_i(v)=h(z_i,v)-h(z_i,u_0).
$$

Record the intended truth triple and the natural three-variable readouts \(X_i(v)\) for every donor template, including the canonical one. Require complete bundles and prespecified support for all truth triples. Each test program is assigned a single canonical reference activation \(h_0\), with canonical intermediate readouts \(X_0\). All baselines receive the same program information.

For each of \(K\) Monte Carlo replicates, sample **one donor program** \(i_k\), uniformly with replacement from the matching intended-truth-triple stratum. Use that same donor's displacements for **all** templates in the replicate:

$$
h_{kv}=h_0+P\delta_{i_k}(v).
$$

Use the unmodified canonical reference when \(v=u_0\). The default edit strength is one; any alternative scaling must be selected on validation and frozen. No donor comes from a test family. Read the three intermediate values using matched forks of each edited prefix to obtain \(X_{kv}^{\mathrm{int}}\).

For a held-out downstream function define each replicate's response rate

$$
Q_{g,k}(z)=\sum_{v\in\mathcal V}\nu(v)\,g(X_{kv}^{\mathrm{int}}).
$$

The primary instability forecast averages the instability *within* each coherent donor replicate:

$$
\boxed{
\widehat{\mathcal I}_g(z)=\frac1K\sum_{k=1}^K2Q_{g,k}(z)(1-Q_{g,k}(z)).
}
$$

This preserves each donor's cross-template response pattern. A separate prediction of the mean output probability for each template is

$$
\widehat q_g(z,v)=\frac1K\sum_{k=1}^K g(X_{kv}^{\mathrm{int}}).
$$

Use this second quantity for template-level prediction scores. Do not compute the primary instability forecast from the pooled template probabilities.

**Why the order of averaging matters.** Write \(Q\) for the random within-replicate response rate and \(H(q)=2q(1-q)\). Then

$$
H(\mathbb E[Q])=\mathbb E[H(Q)]+2\operatorname{Var}(Q).
$$

Pooling rates before evaluating instability counts between-donor variation as within-program rendering variation. For example, suppose 90% of plausible donor response patterns predict 1 on every template and the remaining 10% predict 0 on every template. Every replicate is perfectly stable; applying \(H\) to the pooled rate of 0.9 predicts instability 0.18. The replicate-level estimator instead predicts zero.

This is an exact identity for a specified distribution of \(Q\). The corrected estimator is an unbiased Monte Carlo estimate of the mean instability under that donor-replicate model, when each replicate enumerates the target templates with their fixed weights. It is **not automatically unbiased for the actual test program**. The hypothesis that donor bundles approximate that program's plausible response patterns still needs independent validation. Report the pooled forecast and the variance gap as an ablation, and test joint cross-template flip patterns and instability predictions against the actual held-out model outputs.

The procedure requires three readouts per edited template (the canonical readout is reusable across replicates), and can evaluate held-out functions algebraically from those measurements. The intervention-only predictor never queries the target operations or obtains natural test-paraphrase activations. Log donor identities, costs and intervention parameters; freeze the template library, strata and operation holdout before confirmation. Evaluate against independent natural test renderings.

This is a deliberately strong, falsifiable assumption: complete activation-displacement patterns learned from other programs may not transfer. If they do, with incremental predictive value over the behavioral transport baseline below, that suggests that some nuisance-induced computational response structure is reusable across problems.

### 5.2 Separate the explanations for prediction failure

Let \(p_{\mathrm{nat}}\) be the natural joint readout distribution and \(p_{\mathrm{int},k}\) the joint readout distribution over templates within donor replicate \(k\). Let \(A_{gx}=g(x)\), \(\mathbf q_{\mathrm{nat}}\) be actual downstream output probabilities and write \(p_{\mathrm{int}}=p_{\mathrm{int},k}\) for a single replicate. The following decomposition applies separately to each replicate, before the instability transformation.

$$
\mathbf q_{\mathrm{nat}}-Ap_{\mathrm{int}}
=(\mathbf q_{\mathrm{nat}}-Ap_{\mathrm{nat}})
+A(p_{\mathrm{nat}}-p_{\mathrm{int}}).
$$

The terms represent discrepancy of the measured abstraction and task-relevant transfer discrepancy. Consequently,

$$
\|\mathbf q_{\mathrm{nat}}-Ap_{\mathrm{int}}\|_\infty
\leq \|\mathbf q_{\mathrm{nat}}-Ap_{\mathrm{nat}}\|_\infty
+\operatorname{TV}(p_{\mathrm{nat}},p_{\mathrm{int}}).
$$

Since \(H(q)=2q(1-q)\) is 2-Lipschitz on \([0,1]\), the absolute instability forecast error for each operation is bounded by \(2K^{-1}\sum_k|q_{g,\mathrm{nat}}-Q_{g,k}|\). Thus the response-probability discrepancy bound above can be applied per replicate and averaged, without substituting pooled rates for the primary estimator.

This is a standard decomposition and inequality. These quantities can be measured retrospectively, but measurement error, finite samples and cancellation limit individual causal diagnoses. Natural test readouts must be obtained only for this evaluation and for a separately declared behavioral baseline; they must not be used to adjust the intervention predictor.

### 5.3 The competitors we must beat

**Matched behavioral transport baseline.** Use the natural readouts already recorded for the training donor bank. For the same sampled donor bundle \(i_k\), form its observed template-wise binary flip vectors

$$
F_{i_k}(v)=X_{i_k}(v)\oplus X_{i_k}(u_0),
$$

where XOR is elementwise. Apply these to the test program's canonical readouts:

$$
X_{kv}^{\mathrm{beh}}=X_0\oplus F_{i_k}(v).
$$

Run exactly the same held-out function evaluations and within-replicate instability estimator on these behavioral vectors. This uses the same donor strata, donor draws, template weights, canonical readouts, and program information, but does not learn a causal alignment or apply edits. These training readouts have an acquisition cost that is recorded, even when reused from the bank. This is the primary control for the incremental predictive value of internal intervention. A model of marginal flip rates is a weaker companion baseline; it does not preserve the donor's joint pattern.

| Comparator | Purpose |
|---|---|
| Matched behavioral transport (defined above) | Isolates incremental predictive value of transporting internal displacements over transporting observed donor flip patterns; primary comparison. |
| Direct paraphrase sampling of each target operation | The simplest practical estimator; report performance and cost. |
| Natural prefix sampling with three-variable readouts reused across operations | Separates the benefit of a shared abstraction from the benefit of internal interventions. |
| Independent marginals and pairwise maximum-entropy estimates from the very same edited vectors | Isolates joint dependence beyond lower-order information. For aggregate predictions fit lower-order approximations to each donor replicate's weighted template distribution, then average the resulting instability forecasts. |
| Frozen full-site nuisance deltas and matched random subspace edits | Tests whether causal localization adds anything to perturbation transport. |
| Always-correct semantic forecast (instability zero), prompt-only predictor with template and program structure, and confidence or raw-state predictors where feasible | Controls for task saturation, surface information and ordinary difficulty/uncertainty. |
| Common difficulty factor; explicit intermediate triples | Checks whether joint behavior follows general difficulty or downstream operation error. |

For the finite template population, score aggregate forecasts against its exact instability if enumerated. Direct sampling may access its budgeted subset of natural calls; the remaining evaluation labels are hidden from it. A method may not use evaluation-only calls for prediction or calibration. For a fair comparison of template-level scores, use the same unevaluated template subset for all methods, or report this metric separately for the intervention-only protocol.

**Cost and scientific objective.** For \(V\) templates, ordinary natural prefix sampling needs approximately \(3V\) readout continuations, whereas PRISM needs approximately \(3KV\) plus edit recomputation and alignment costs (the shared canonical reference can be reused). A computational advantage is unlikely for the short initial programs. Drop efficiency as a claimed contribution. Record GPU work, wall-clock time, prefill, readout and training costs for sound comparisons; permit prefix caching equally. Where feasible include matched-budget comparisons, without promising a break-even point. The claim we must establish is that a causally localized response structure transfers and predicts instability beyond matched behavioral transport. A result that only demonstrates computational reuse by the external evaluator would not substantiate this claim.

## 6. Minimal experiment and decision rules

| Phase | Proposed scope | Decision |
|---|---|---|
| Feasibility | 30–50 diverse program families, 32 templates, 2 small open models, 3 variable readouts and a compact set of AND/OR/majority/XOR and two-variable operations | Establish variable-error rates, matched predictive validity, readout reliability, and actual compute cost. |
| Mechanistic pilot | One viable model first; run the full-site recovery gate, validate a frozen alignment at the accepted site, then run Experiment A across fresh families | Continue only if full-site recovery replicates, edits are target-specific and projected response reproduction improves over controls. |
| Confirmation | Fresh families and held-out operation combinations; use 128–256 verified templates if feasible, or preregister a smaller finite target population and pooled test | Run coherent-donor Experiment B and the matched behavioral transport baseline with identical donor draws; include direct sampling and cost comparisons. |

These sizes are planning values. Fix the confirmatory analysis after the pilot, including power, a minimum meaningful effect, splits, donor support, \(K\), target template distribution, and the operation holdout. At \(q=0.5\), 32 independent renderings give an approximate standard error of 0.088 for a probability estimate. They are a feasibility sample. If the finite declared template population is enumerated exhaustively, its instability is exactly defined for that population; broader generalization still requires replication.

**Primary outcomes:** test-family macro-averaged squared error in aggregate instability and the Brier score of template-level predicted probabilities against actual outputs. Choose aggregate instability error as the primary confirmatory prediction endpoint. Report paired family-bootstrap confidence intervals, per-operation and per-model effects, Monte Carlo variability across donor bundles, and actual computational costs. For Experiment A, preregister one pooled paired signed-response discrepancy as its primary endpoint; use the conditional flip analysis as supporting detail.

Readout validity is essential. Use same-index forks, alternative query wording, explicit independently randomized triples, direct downstream evaluation on explicit triples, and separately trained readouts if feasible. Even independently trained readouts can have correlated errors. Require robustness across measurement methods before interpreting higher-order dependencies as properties of the model.

### What would falsify the hypothesis?

| Result | Implication |
|---|---|
| Matched readouts cannot predict actual held-out consumers even within a regime | The proposed computational abstraction is inadequate. |
| No candidate site passes the full-site recovery gate | Do not fit or interpret a localized predictor for that site; use only the behavioral investigation if no alternative passes. |
| Projected edits fail on semantic controls | No defensible causal localization claim. |
| Natural response changes are explained equally well by random or complementary edits | Candidate causal subspace adds no demonstrated specificity. |
| Experiment A works but B fails | Local diagnostic evidence, but no demonstrated cross-problem prediction. |
| Joint estimates add no predictive value over marginal/pairwise estimates | Reject the joint-dependence prediction hypothesis for these tasks. |
| Matched behavioral transport predicts as well as PRISM | No demonstrated incremental prediction value from transporting internal displacements; interpret C2 separately. |
| Natural behavioral sampling performs as well or better | No demonstrated practical prediction advantage from interventions in this setting. |
| All three stages succeed on held-out families | Evidence for mechanistically informed instability prediction within the studied domain. |

None of these outcomes alone proves a universal property of reasoning models. If the central mechanism or prediction fails, revise the paper's scope rather than recharacterizing a failed hypothesis as a success.

## 7. Novelty and closest literature

The novelty claim concerns a specific prospective empirical result: **joint causal responses learned under a frozen intervention policy forecast which unseen downstream computations will be unstable under independent natural rewording, with evidence of a localized causal contribution.**

Existing work covers much of the surrounding territory:

- Geiger et al., [Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability](https://jmlr.org/papers/v26/23-0058.html), JMLR 2025. Provides our conceptual and theoretical foundation.
- Huang et al., [Internal Causal Mechanisms Robustly Predict Language Model Out-of-Distribution Behaviors](https://proceedings.mlr.press/v267/huang25af.html), ICML 2025. Particularly close precedent. They predict output correctness from causally identified variables and use counterfactual simulation under background perturbations. PRISM must show new value in joint dependence, natural presentation instability, and unseen downstream consumers.
- Wu, Geiger and Millière, [How Do Transformers Learn Variable Binding in Symbolic Programs?](https://arxiv.org/abs/2505.20896), 2025. Variable binding and representation localization are already studied.
- Qin et al., [Evaluating and Explaining Prompt Sensitivity of LLMs Using Interactions](https://proceedings.mlr.press/v306/qin26i.html), ICML 2026. Studies interaction changes under prompt variations even when outputs remain stable.
- Ma et al., [Hidden APIs in Language Models: Discovering Reusable Causal Interfaces from Forked Futures](https://arxiv.org/abs/2607.27617), 2026. Close precedent for using forked responses to characterize reusable interfaces. Compare the full experimental protocols before claiming novelty.
- Kotawala, [Locally Coherent, Globally Incoherent](https://arxiv.org/html/2605.30335), 2026. Applies coherence polytopes in multi-component LLM systems. The geometry of compatibility is established and is not our new method.
- Ghosh, Kumar and Garg, [Measurement Validity and Representation Dynamics of Confidence Signals in Large Language Models](https://arxiv.org/pdf/2610.25846), 2026. Emphasizes prompt-only baselines for internal confidence prediction.

A fuller priority search is required, particularly concerning perturbation transfer, paired causal abstraction tests, and prediction of joint responses. No priority claim is established by this brief. The algebra, additive patching, interchange intervention framework, and forked experiment alone are insufficient contributions.

## 8. Questions for independent reviewers

Please evaluate the proposal without assuming it should succeed. Prioritize concrete counterexamples and the smallest experiment that would distinguish between them.

1. Does the matched-response formulation add useful information, and does the proposed intervention establish a sufficiently specific causal claim?
2. Is transport of complete donor response patterns a credible model of uncertainty for a new problem? Does replicate-level prediction preserve the distinction between within-program rendering effects and between-donor variation? Are there leakage, cache, or off-distribution intervention problems?
3. Which existing papers already answer the proposed joint, cross-operation instability prediction question? Identify exact overlap.
4. Does PRISM offer additional evidence or predictive value beyond the same-donor behavioral flip transport baseline? What simpler explanation would account for the same result?
5. Is the full-site recovery gate adequate to screen for bypassed representations? Are the controls adequate for correlated readout errors and deterministic recomputation?
6. What is the smallest decisive experiment? Which outcomes would support rejection, a narrower paper, or further development?

The [official ICML 2027 dates](https://icml.cc/Conferences/2027/Dates), verified on December 25, 2026, list the abstract deadline as January 14 and full submission deadline as January 22 (AoE). Review feasibility accordingly.

---

## Appendix A — Supporting identification math

The original identification framework remains useful for interpreting uncertainty, but should occupy limited space in the paper.

Every Boolean function \(g\) has a unique multilinear expansion \(g(x)=\sum_S a_S\prod_{i\in S}x_i\), so \(\mathbb E[g(X)]=\sum_S a_S\mu_S\). Moments up to order \(k\) identify this expectation for all distributions exactly when the multilinear degree is at most \(k\). Sufficiency follows from the expansion; necessity follows by taking two small opposite perturbations of the uniform mass vector in the null space of all measured monomials that have different inner products with \(g\). This standard result motivates higher-order analysis.

For three bits, let \(t=\mu_{123}\). Nonnegativity of the eight joint masses yields

$$
\begin{aligned}
L_t=\max\{&0,\mu_{12}+\mu_{13}-\mu_1,\mu_{12}+\mu_{23}-\mu_2,\mu_{13}+\mu_{23}-\mu_3\},\\
U_t=\min\{&\mu_{12},\mu_{13},\mu_{23},1-\sum_i\mu_i+\sum_{i<j}\mu_{ij}\}.
\end{aligned}
$$

For feasible lower-order moments, \(t\in[L_t,U_t]\) is sharp. For any function \(g\), the third-order coefficient is

$$
c_g=g(111)-g(110)-g(101)-g(011)+g(100)+g(010)+g(001)-g(000).
$$

Thus the output-probability identification width is \(|c_g|(U_t-L_t)\). More generally, solve linear programs minimizing and maximizing \(\sum_xg(x)p(x)\) over the probability simplex compatible with measured moments. Use simultaneous confidence constraints for noisy moments. Map the probability interval through \(2q(1-q)\) to obtain its instability interval.

The response vector across operations is compatible with a single distribution if \(\mathbf q=Ap\) for some \(p\in\Delta^7\). Distance to this polytope can be reported as a secondary population-level diagnostic. Independently recomputing variables from the same distribution can satisfy the constraints exactly; membership does not establish shared internal state. The main experiment instead uses matched responses and controlled interventions.

For a population sampled through \(N\) iid binary renderings, the unbiased pairwise disagreement estimator is \(2N\widehat q(1-\widehat q)/(N-1)\). When exhaustively evaluating the specified finite population, use its exact collision probability instead.

---

*Research status: proposed, pending independent scrutiny and experimental validation.*
