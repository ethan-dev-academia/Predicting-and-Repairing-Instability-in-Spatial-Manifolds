# Brev readiness audit

## Saved evidence integrity

A fresh clone confirmed the published setup. The run notebooks now bind each program block to its model and run, verify the Stage 0 console checksum, and reconstruct the Stage 1 and 2 scores from the stored blocks before allowing the next stage. Stage 3 can be audited from the stored answer logits and program records. Use the CPU-only audit commands in the [run guide](README.md). No production runs were started in this audit.

## Code and run-guide check

The three preflights passed in fresh Jupyter kernels without importing PyTorch. All seven Bash blocks in the run guide passed syntax checks. The guide now puts the model cache and run outputs on the checked volume, uses the active Python environment for notebook execution, and identifies the saved result that controls each handoff.

The later-stage preflight verifies the split and confirmation hashes. Stage 3 rejects a Stage 2 result with an undefined agreement bound or F1 advantage. No model jobs were started for this check.

## What passed locally

- The notebooks load in a fresh Python process. Their default modes load no weights. Stage 1 checks its split before loading weights, Stage 2 requires completed Stage 1 evidence, and Stage 3 requires Stage 2 to pass with both wordings on both readers.
- The pilot has 10 depth-three and 30 depth-four families. The symbolic solver agrees on all 320 assignments, and each family has four assignments per context bit. The effective pilot split hash is `e618e749de4e3551366d78db0dbd5b4afbd626d5bfcab045d4d20218bbc4998f`. The confirmation hash is unchanged.
- Synthetic checks cover missing and failed stage evidence, a 20% nonzero-instability boundary, corrupted Stage 1 logits, the exact shuffled counts, Stage 3 flip thresholds, donor transport and forecast sealing.
- A local CUDA smoke test used the pinned Phi-3 and Granite tokenizers, randomly initialized two-layer models, a three-token reasoning budget, and the corresponding float16 and float32 precisions. It exercised fork, zero edit, self-replacement, query order, nonzero replay, logit file round trips for both wordings, and the full-site readout and norm-matched control. An earlier exploratory Phi fixture changed a greedy token in its nonzero replay. The stage gates still require exact token agreement on the deployed checkpoints.

## What Brev still has to establish

The production checkpoints have no passing two-model Stage 0 result. Run the small Stage 0 screen first. The command replays the frozen primary screen, and the notebook retains the historical numeric retries separately. Both eligible checkpoints need fresh passing trajectory checks before Stage 1 can start.

Stages 0–3 have commands in the [Brev guide](README.md). They have not been run end to end on Brev. Stages 4–7 have split definitions, analysis functions, and input checks. The differentiable alignment trainer and later acquisition and confirmation runners still need implementation after the relevant gates. No confirmation outcomes were opened for this audit.
