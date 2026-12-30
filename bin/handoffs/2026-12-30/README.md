# PRISM Phase 1 handoff

**Phase 1 has not run. The checked-in Phase 1 entry point still requires a passing constrained-reader Phase 0 report.** Use the material here to adapt and validate the native measurement path before launching a larger GPU run.

| Evidence | Result |
| --- | --- |
| Original constrained Stage 0 | Completed on the L40. No readers qualified. Commit `7f60503` includes the float32 probability-rounding fix used for that run. |
| Phi-3 native interface | 84.1% held-out graph accuracy with the selected parser, versus 79.2% constrained. Native majority and XOR missed thresholds. Both sampled trajectory depths passed. |
| Qwen 7B native interface | 97.7% held-out graph accuracy with the selected parser, versus 82.5% constrained. All behavioral thresholds passed under SDPA. The depth-four nonzero XOR replay exceeded the logit tolerance with identical greedy decisions. |
| Qwen eager follow-up | Eager attention passed both sampled depths. The failing XOR check fell from 1.569 to 0.236 times the allowed error. The full eager behavior rerun was paused at 12 of 288 prefixes. |
| Mistral Nemo | BF16 eager, 512 tokens. Explicit controls reached 89.8% and 96.9% under the two query wordings. OR extraction failed on 5/32 and 2/32 answers, above the 5% limit in both. The graph and cache phases were skipped. |

## Phase 1 dependencies

1. Carry the frozen native parser forward and specify what logits the recorder saves when an answer may follow Markdown, LaTeX, or multiple declarations. The [current collector](../../PRISM_Stage_1.ipynb) calls the constrained decoder and assumes its final digit argmax agrees with the stored full-vocabulary logits.
2. Keep the runtime, attention backend, tokenizer revision, query wording, answer-token mapping and parser hash bound to the evidence. The original native interface behavioral report used SDPA. The passing Qwen sampled mechanical report used eager attention for both cached decoding and full recomputation.
3. Complete the native eligibility checks before a Phase 1 run. The [interface notebook](../../PRISM_Measurement_Interface.ipynb) checks two queries at each of two depths. The Stage 1 notebook's existing Stage 0 verifier expects both wordings, its extended query set, batch and observation-layer invariance, and compatible saved evidence. The float32 bound is `abs(cached - full) <= 0.002 + 0.0001 * abs(full)` along with exact greedy decisions.
4. Record family reuse. The interface evaluation used 15 families drawn from the Phase 1 feasibility allocation and one otherwise-unused depth-three family. The Mistral screen stopped before generating on its proposed development graph families. Confirmation received no inference.

## Open the evidence

- [Interface report](reports/interface-qualification.json) and [selected-parser results](reports/selected-native-parser.json)
- [Qwen eager mechanics](reports/qwen-eager-mechanics.json)
- [Mistral Nemo micro-pilot](reports/mistral-nemo-micro-pilot.json) and [feasibility notebook](../../PRISM_Nemo_Feasibility.ipynb)
- [Raw data archive](prism-run-data.tar.gz) and [SHA-256 checksum](SHA256SUMS)

The archive contains the original launches and preflights, Stage 0 raw rows and frozen reader selection, both interface banks and all 2,592 completed prefix records, frozen parsers, trajectory checks, Qwen diagnostic scripts and partial eager outputs, and all 256 Mistral control responses. Checkpoints and virtual environments can be recreated from the pinned revisions and recorded package versions.

From `bin`, check and extract the archive into a new run directory or a fresh checkout. The notebooks and diagnostic scripts look for their prior evidence under `bin/runs`.

```bash
(cd handoffs/2026-12-30 && sha256sum -c SHA256SUMS)
mkdir -p runs
tar -xvkzf handoffs/2026-12-30/prism-run-data.tar.gz -C runs
```

For exact source provenance, the legacy constrained retry uses Git commit `7f60503cf46f3f0126f2376b0d575e5936fa3c76`. The interface and Nemo runs loaded base notebook sources from `f71ccd72c6e4ddbf35a7b2f8b63b7aea099d5be3`. The archive keeps the original SDPA interface notebook at `qwen-cache-diagnostic/interface-original.ipynb`. The checked-in interface notebook includes the later eager configuration. Diagnostic artifacts retain their recorded environment and the exact checkpoint revisions.
