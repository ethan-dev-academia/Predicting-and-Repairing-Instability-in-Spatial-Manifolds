# Stage 0 reader qualification

Run the Stage 1 notebook with `PRISM_RUN=stage0` using the [Brev run guide](brev/README.md). The saved Stage 0 notebook outputs document the historical reader screens.

## Reader comparison

- Run the 128-token free calculation, the 384-token free calculation, and the 128-token numeric calculation on Phi-3 Mini. Run the short free calculation on Granite and the numeric calculation on Qwen2.5-7B-Instruct. Use the pinned revisions, float32, native chat, and the same final digit cue. The original Phi-3 screen used float16.
- Use 24 exploratory programs and 24 qualification programs, with three disjoint graph families per bank. Both banks contain depths three and four and all eight truth triples in every family. Qualification covers all three sharing levels. Score two audited templates and both query wordings. Use independently shuffled balanced explicit triples for each wording and phase.
- Select one variant per checkpoint using exploration. Rank by whether it passed, its worst consumer balanced accuracy, its worst exact triple accuracy, its worst pooled accuracy, then the shorter budget. Save the selected variant and both bank hashes before qualification. Audit recomputes the ranking and behavioral scores from the raw rows.
- Record the selected revision, calculation format, budget, digit IDs, raw decisions, calculation tokens, stop reasons, and digit probability masses. Report per-variable accuracy, per-consumer balanced accuracy, exact triple accuracy, shared readout accuracy, matched agreement, and agreement across wordings.

## Eligibility

For each wording on the qualification bank, require 75% pooled and shared readout accuracy, 75% accuracy on each variable, 75% balanced accuracy on each consumer and explicit-triple control, and 50% exact triple accuracy. For pooled ordinary responses, each ordinary query, and each explicit-triple control, require at most 10% cap stops, at most 10% of rows with less than 5% digit mass, and at least 10% mean digit mass. All rows contribute to the accuracy metrics. These cutoffs are prospective protocol choices.

Readers that pass behavior must also pass full-forward, zero-edit, self-replacement, query-order, and nonzero-replacement checks at both depths under both wordings. Check exact greedy trajectories and final digits, and compare logits within the frozen tolerances. Compare query batches of size 1, 3, 4, 7, and 10 with a common reference, including the actual core, consumer, and transport groups. Compare the no-edit delimiter cache at every observation layer with the unhooked result, and verify the corresponding decisions.

Run the behavioral and mechanistic stages independently for each eligible model. Stage 1 retains the pooled accuracy and instability gates and applies the per-query accuracy and calculation quality criteria. Stage 2 crosses readout and consumer wordings, and requires the explicit-triple controls under both wordings. Each crossing needs at least 70% agreement per operation, a positive lower family-bootstrap bound on pooled matched agreement advantage, and a pooled flip F1 advantage of at least 0.10. Stage 3 uses a site selected on Validation 1 and frozen before Validation 2. A passing site on one model supports a single-model pilot. Cross-model replication requires independent results for the corresponding experiment.

The graphs compute Boolean chains followed by three XOR outputs. Graph families with different sharing can contain the same operator sequence. Interpret family transfer within this finite population.

## Historical results

The primary run produced no eligible checkpoint. The targeted Phi-3 XOR retry changed only the XOR suffix to request the numeric sum and the remainder after division by two. It passed the explicit XOR control at 8/8, but the ordinary XOR score stayed at 3/8. Phi-3 cleared the shared-readout bar at 83.3%. Its other six ordinary query results were reused because their instructions and tokens were unchanged. The Granite retry used the fresh exploratory programs, worded rules, and a request for concrete intermediate bits. It stayed at 44.4% shared accuracy. Qwen stopped after the explicit-triple control, so the worded program format was not evaluated on that checkpoint.
