# PRISM on Brev

See the [readiness audit](AUDIT.md) for the checks already run and the gates still open.

Start a single-GPU Brev instance and clone the repository with its Git history. Use Python 3.11 and a CUDA 12.8-compatible driver. A 24 GiB GPU with a 20 GiB model budget is a starting point. Allow about **250 GiB of free disk** on the volume used for runs and weights. The raw final logits through Stage 2 can use about 131 GiB for Qwen plus Granite before adding traces, checkpoints, or Stage 3 files. Models load one at a time. [NVIDIA Brev documentation](https://docs.nvidia.com/brev/getting-started/overview)

## Set up the environment

From the repository root:

```bash
cd bin
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install torch==2.9.1 --index-url https://download.pytorch.org/whl/cu128
python -m pip install -r brev/requirements.txt
python -m pip check
python -m ipykernel install --sys-prefix --name prism
nvidia-smi
```

Use the first GPU below. On a larger GPU, set `PRISM_GPU_GIB` higher while leaving room for the KV cache and the trajectory checks. Use the same GPU budget and software versions for Stage 0 and Stage 1.

```bash
export CUDA_VISIBLE_DEVICES=0
export PRISM_GPU_GIB=20
export PRISM_RUN_DIR="$PWD/runs/brev-pilot"
export HF_HOME="$PWD/runs/huggingface"
mkdir -p "$PRISM_RUN_DIR" "$HF_HOME"
python -m pip freeze > "$PRISM_RUN_DIR/environment.txt"
df -h "$PRISM_RUN_DIR" "$HF_HOME"
```

## Run one step at a time

Run all three preflights before starting a model job. They check the split and templates, report which evidence is missing, and print the later validation roles. They need no GPU and load no weights. A message that a stage is held is expected on a fresh run directory.

```bash
(
  set -e
  for notebook in PRISM_Stage_1 PRISM_Stage_2 PRISM_Stages_3_to_7_Setup; do
    PRISM_RUN=preflight python -m nbconvert --to notebook --execute "$notebook.ipynb" \
      --ExecutePreprocessor.kernel_name=prism \
      --output "${notebook}_preflight.ipynb" --output-dir "$PRISM_RUN_DIR"
  done
)
```

The small Stage 0 run replays the frozen primary reader screen, including the explicit-triple controls and comparison with the previous scratchpad. Eligible checkpoints are checked first on the original queries, then at both target depths with the exact ten-query pilot batch. This command uses the primary screen. The historical numeric retries are documented in the [Stage 0 notebook](../PRISM_Stage_0.ipynb) and [measurement protocol](../PRISM_Measurement_Protocol.md). If the primary screen fails, resolve the screen and record fresh passing evidence for both selected readers before promoting them.

```bash
PRISM_RUN=stage0 python -m nbconvert --to notebook --execute PRISM_Stage_1.ipynb \
  --ExecutePreprocessor.kernel_name=prism \
  --ExecutePreprocessor.timeout=-1 --output stage0-executed.ipynb \
  --output-dir "$PRISM_RUN_DIR"
```

Read `stage0.json` and the executed notebook. The notebook command can finish successfully while the measurement reports `"status": "fail"`. Use the JSON status for the handoff. The JSON records the two-model decision, raw ordinary and scratchpad responses, the revisions and digit IDs, runtime, and maximum trajectory logit deviations. The notebook and `stage0-console.log` capture the raw explicit-triple controls. The console file is saved as the primary screen runs, so it is available if execution stops early. Use a new run directory for a new Stage 0 attempt.

The [pilot plan](stage1.json) freezes **40 families** at depths 3 and 4 (10 at depth 3 and 30 at depth 4). It retains the 33 eligible families from the Stage 0 manifest and adds seven previously unused families. The pilot drops the seven shallow families. Preflight checks the supplement against every partition and verifies all 320 labels with the independent solver. The Stage 0 manifest and confirmation assignments are unchanged. Stage 1 saves `pilot-split.json` with the exact assignments and the effective split hash.

Once the saved Stage 0 result passes, start Stage 1. Each model command checks that its source files are committed. The notebook also checks available disk space before recording a model's logit bank.

```bash
PRISM_RUN=stage1 python -m nbconvert --to notebook --execute PRISM_Stage_1.ipynb \
  --ExecutePreprocessor.kernel_name=prism \
  --ExecutePreprocessor.timeout=-1 --output stage1-executed.ipynb \
  --output-dir "$PRISM_RUN_DIR"
```

Use the same command to resume an interrupted pilot with the same source commit, run directory, config, and environment. Run one writer per run directory. Each completed program is stored under `stage1/<model>/<program>/` with all 32 templates, the ten answers per template, reasoning traces, and full final vocabulary logits in `final_logits.safetensors` (template × query × vocabulary). The trajectory logit comparisons are in Stage 0. Pilot wall hours count time spent collecting and saving program blocks. `stage1-summary.json` contains the model-level pass decision and accuracy, flip rate, and instability by operation, depth, and template where applicable. Copy the run directory off the instance before deleting it.

## Stage 2 · Readout validity

Keep the same run directory. Stage 2 checks the Stage 0 and Stage 1 evidence before loading a model. It uses the original Stage 1 answers and collects one alternate set of readout and downstream answers. Budget disk for another bank of final logits with seven queries per prefix.

```bash
PRISM_RUN=stage2 python -m nbconvert --to notebook --execute PRISM_Stage_2.ipynb \
  --ExecutePreprocessor.kernel_name=prism \
  --ExecutePreprocessor.timeout=-1 --output stage2-executed.ipynb \
  --output-dir "$PRISM_RUN_DIR"
```

`stage2-summary.json` reports each wording and model. Shuffled agreement is the exact average with readout triples reassigned within a program. Shuffled flip F1 uses the expected confusion counts under a within-program permutation of the renderings. Flip scores use all distinct template pairs. The 95% interval resamples families 10,000 times. Both wordings must have a positive lower agreement bound and an F1 advantage of at least 0.10 for each model. Explicit-triple results are reported separately. Use the same invocation to resume.

## Stage 3 · Full-site gate

The [later stages notebook](../PRISM_Stages_3_to_7_Setup.ipynb) prints the split roles in its default mode. The Stage 3 mode requires passing Stage 2 evidence, searches every fourth layer on 15 Validation 1 families, and saves one site per model before testing it on 15 fresh Validation 2 families. It saves reasoning traces and both raw answer logits at each final decision. The layer search is a separate GPU job and is substantially larger than a cache smoke test.

```bash
PRISM_RUN=stage3 python -m nbconvert --to notebook --execute PRISM_Stages_3_to_7_Setup.ipynb \
  --ExecutePreprocessor.kernel_name=prism \
  --ExecutePreprocessor.timeout=-1 --output stage3-executed.ipynb \
  --output-dir "$PRISM_RUN_DIR"
```

This setup tests the delimiter. A later search at another position needs a predefined token correspondence and a replay check for that position. Read `stage3-summary.json` for the fresh gate and its family-bootstrap intervals. A failed or unevaluable gate holds the alignment stage.

## Verify saved runs without inference

Use the same checked-out commit, Python environment, and run directory. The audit reads stored artifacts, so it can also run on a machine with no GPU. The first command verifies the latest completed result through Stage 2. The second verifies a completed Stage 3 result and its upstream evidence.

```bash
PRISM_RUN=audit python -m nbconvert --to notebook --execute PRISM_Stage_2.ipynb \
  --ExecutePreprocessor.kernel_name=prism \
  --ExecutePreprocessor.timeout=-1 --output verify-stages-0-to-2.ipynb \
  --output-dir "$PRISM_RUN_DIR"

PRISM_RUN=audit python -m nbconvert --to notebook --execute PRISM_Stages_3_to_7_Setup.ipynb \
  --ExecutePreprocessor.kernel_name=prism \
  --ExecutePreprocessor.timeout=-1 --output verify-stage3.ipynb \
  --output-dir "$PRISM_RUN_DIR"
```

Audit mode checks the Stage 0 console hash, checksums the saved logit files, and recomputes the Stage 1 and 2 results from the program blocks. Stage 3 also checks the saved binary decisions against their answer logits and reconstructs the layer choice and fresh gate. A verified result can still report a scientific fail. Artifacts from earlier notebook revisions need their original checkout because the hashes bind each run to its source.

## Stages 4–7 · What is prepared

| Stage | Setup in the notebook | Still needed before a run |
| --- | --- | --- |
| 4 | Semantic swaps from 89 eligible alignment-training families, separate validation assignments, rank grid | Passing fresh site gate, differentiable alignment trainer, frozen objective and random-control margin |
| 5 | Displacement conditions, signed-response error, family-bootstrap helper | Accepted alignment, model runner for paired edits on the reserved Validation 2 assignments |
| 6 | 20 baseline-selection families, three behavioral transports, candidate scoring and freeze checklist | Donor extraction, baseline scores, powered sample size and tagged preregistration |
| 7 | Reserved operations, within-donor estimator, forecast file hashing | Frozen model and baselines, confirmatory forecast and outcome runners, primary analyses |

The 89 eligible training families come from the 100-family alignment partition after applying depths 3 and 4. The donor bank has 50 distinct families per truth triple. Validation 2 reference assignments for the fresh full-site gate and Experiment A are disjoint. The confirmation split remains sealed.
