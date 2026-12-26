# Stage 0 measurement protocol

## What is frozen

- Use the corrected 32-template bank and the depth-three and depth-four population. The split manifest records the replacements, exact assignments, and unchanged confirmation hash.
- Use native chat with one common prefix ending at `[END]`. Query each of `v1`, `v2`, `v3`, AND, OR, majority, and XOR separately. Only the explicit-triple positive control provides the intermediate values. Ordinary runs supply the original premises and rules.
- Decode unrestricted calculation tokens greedily. Stop on model EOS, `END_CALC`, a line starting with `Final:`, or 128 new tokens. Keep emitted non-EOS tokens as context. Append the separately tokenized newline, `Final (0 or 1):`, newline cue. Select the higher-logit single digit with ties going to zero. A missing marker or EOS still yields a final decision.
- Keep the same eight fresh cases for the two original candidates and the previous scratchpad comparison. Each depth has balanced truth values for every intermediate, and all eight truth triples occur overall. The worded Qwen fallback uses a separate frozen exploratory sample.
- Require at least 75% shared readout accuracy, averaging the three sharing levels equally. The explicit-triple control checks for at least 75% balanced accuracy on each consumer. Report label counts, unshared readouts, exact triples, matched versus shuffled agreement within depth, and both constant-answer baselines.
- Only repeat the full trajectory cache tests for a pair that qualifies. Check greedy calculation tokens, stop behavior, final digit, and logits at every choice. The nonzero test compares a replacement with a full forward that installs the same vector at the same block and token.

The checkpoint revisions, precision, answer IDs, software versions, seeds, and test tolerances are recorded in the notebook and run output. The first measurement code tries Phi-3 in float16, Granite in float32, and the exploratory Qwen checkpoint in float32. Float32 uses the existing absolute tolerance of 0.002 and relative tolerance of 0.0001. The float16 absolute tolerance is 0.15. Greedy choices must agree exactly.

## What the small run cleared

The primary run produced no eligible checkpoint. The targeted Phi-3 XOR retry changed only the XOR suffix to request the numeric sum and the remainder after division by two. It passed the explicit XOR control at 8/8, but the ordinary XOR score stayed at 3/8. Phi-3 cleared the shared-readout bar at 83.3%. Its other six ordinary query results were reused because their instructions and tokens were unchanged. The Granite retry used the fresh exploratory programs, worded rules, and a request for concrete intermediate bits. It stayed at 44.4% shared accuracy. Qwen stopped after the explicit-triple control, so the worded program format was not evaluated on that checkpoint.

There is no selected pair. Do not launch the full bank with these settings. Resolve the ordinary parity readout and repeat the small screen on fresh programs before scaling. On that next screen, choose the calculation budget before inference and log the cap rate. The existing Phi-3 ordinary run reached its 128-token cap on 55 of 56 queries despite always yielding a final digit.

## Running the larger feasibility experiment

Use a CUDA machine with enough VRAM to keep a full model and its cache on the GPU. A 24 GiB card is a reasonable starting point for the two current checkpoints one at a time in float32. This is a capacity estimate, not a throughput benchmark. Use the committed notebook and retain its model and tokenizer revisions. The tested environment used PyTorch 2.9.1 with CUDA 12.8 and Transformers 4.51.3, plus Accelerate, SentencePiece, and nbformat.

1. Clone the repository and start the kernel in `bin`. Keep a copy of the executed notebook and `PRISM_Split_Manifest.json`. Verify the manifest and template hashes before inference.
2. Load the notebook definitions through the final free-reader cells. Skip the historical `RUN_...` blocks when loading definitions. Use only checkpoints and formats that pass the fresh behavior and full-trajectory cache screens. Retest the cache checks if deployment changes precision, tokenization, or attention backend.
3. Take `FINAL_SPLITS["feasibility"]` filtered to `TARGET_DEPTHS`. For each model and each fixed template, render the shared prefix with that template, call `prepare_free` once per program, and pass the resulting groups to `decode_free`. Branch over `LOCAL_QUERIES`. Use the scored case rows and `score_behavior` for canonical measurement. Preserve per-program, per-template, and per-operation rows for natural flip estimates. Run small batches first and write checkpoints as each family finishes.
4. Measure the natural responses before committing to a site. Use `site_selection` for exploration and `site_validation` for the frozen full-site recovery test. Test the donor replacement and same-truth, unrelated-family norm-matched control using the same generation and forced final-bit path. Count distinct natural flip pairs separately from operation-level flips and retain the paired family bootstrap. The brief requires 30 natural flip pairs from at least 10 validation families, at least 50% recall and precision, at most 10% false flips, and a 0.10 F1 advantage.
5. Keep confirmation untouched. Train no alignment unless the formal recovery gate passes. A small smoke result, a high digit probability, or passing cache tests alone does not satisfy that gate.

To load the current definitions without launching the historical runs, use this from the notebook directory. It also checks the committed manifest against the split produced by the notebook.

```python
import json
from pathlib import Path
import nbformat

nb = nbformat.read("PRISM_Stage_0.ipynb", as_version=4)
skip = {"run-provenance", "stage0-13", "local-stage0-fp32"}
env = {}
for cell in nb.cells:
    if cell.cell_type == "code" and cell.id not in skip:
        definitions = cell.source.split("\nRUN_", 1)[0]
        exec(compile(definitions, cell.id, "exec"), env)

manifest = json.loads(Path("PRISM_Split_Manifest.json").read_text(encoding="utf-8"))
assert env["hash_json"](manifest["splits"]) == env["FINAL_MANIFEST"]["split_sha256"]
eligible_programs = [
    p for p in env["FINAL_SPLITS"]["feasibility"]
    if len(p["family"][0]) in env["TARGET_DEPTHS"]
]
```

Once two readers qualify, load one with `load_finish_reader`, preserving its selected precision and increasing only the weight placement budget to fit the external GPU. Keep the selected query instructions fixed. The numeric XOR retry sets only `QUESTIONS["XOR"]`; the exact suffix is in `numeric_parity`. For a canonical or rewritten program, call `prepare_free(reader, rendered_prefix, LOCAL_QUERIES, midpoint_layer)`, take the first returned value, and pass it in a list to `decode_free`. The returned rows are in query order. Save the split hash, checkpoint revision, template index, family, truth triple, all four downstream decisions, and the three intermediate readouts with the raw calculations.
