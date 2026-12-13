---
name: datawars-project-gen
description: >-
  Generates DataWars-style Whole-Task practice labs (.py + pytest or .ipynb +
  black-box check) for a pre-defined Cluster ID in INTERVIEW_TRACKER.md, using
  real Kaggle datasets or edge-case tensor streams and delegating hidden test
  creation to an isolated subagent so answers never leak. Use when the user says
  "Start <Cluster-ID>", "Prep <Cluster-ID>", or asks for a practice project/lab.
---

# DataWars-Style Whole-Task Lab & Black-Box Grader Skill

Generate **one cohesive, multi-concept engineering mission** per Cluster ID—never 10 isolated syntax drills, and **never** visible expected-formula `assert` cells.

## Step 1: Lock Scope & Check Weak-Spot Ledger
1. Read `INTERVIEW_TRACKER.md` for the requested `Cluster ID` (e.g., `NP-C1`, `PD-C1`, `ML-C1`):
   - Note its **constituent modules**, **format** (`.py` vs `.ipynb`), and **Core Interview Failure Mode**.
   - Check if the constituent modules' `revision.md` files exist yet; if any are missing, create them first using `ml-revision-notes`.
2. Check the **Weak-Spot Ledger** in `INTERVIEW_TRACKER.md`:
   - If there is an `Active` blind spot from an earlier cluster that naturally fits, dedicate **1 milestone (~15–20% of the lab)** to re-testing it without announcing the trick inside the milestone prompt (tell the user briefly in chat that 1 milestone includes deliberate regression).

## Step 2: Failure-Mode-First Scenario & Data Preparation
Create the cluster folder `<Track>/Labs/<Cluster_ID>_<Short_Slug>/`:

- **Anchor on the Failure Mode First, Story Second**:
  - Design the dataset and mission around the exact real-world bug/trap listed for that cluster in `INTERVIEW_TRACKER.md` (e.g., view-mutation buffer corruption, `float32` Softmax overflow, `many_to_many` join explosion, temporal lookahead leakage, 1% class imbalance, repeated `patient_id` requiring `GroupKFold`).
- **Data Sourcing**:
  - **Tabular / Investigative `.ipynb` clusters (`Pandas`, `EDA`, `Applied ML`, `MET`)**: Use the **`kaggle`** MCP (`search_datasets` -> `list_dataset_files` -> `download_dataset`) to pull an authentic CSV/Parquet dataset into `<Lab_Dir>/datasets/` (sample to target row count if >100K rows unless testing performance, and document provenance in `<Lab_Dir>/datasets/README.md`). Use synthetic multi-table generators only when testing relational star-schema orphan keys or specific corrupt I/O encodings. Ground domain thresholds via `tavily_tavily`.
  - **Algorithmic / Tensor `.py` clusters (`NumPy`, `Math`, `From-Scratch ML`, `Modern_AI`)**: Provide clean type-hinted function/class signatures in `challenge.py` (or `pipeline.py`), plus a tiny exploratory `smoke_example.py` docstring/main block with toy shapes so the learner can inspect inputs, while hidden tests evaluate randomized & edge-case shapes.

## Step 3: Author the Unscaffolded Learner Brief
Every Cluster Lab must include:
1. **Mission Context & Engineering Constraints** (e.g., *"Pure NumPy vectorization — zero Python `for`/`while` loops or list comprehensions over data rows"*, *"Do not mutate input arrays in-place"*, *"Peak intermediate allocation O(N·D), never O(N²·D)"*).
2. **4 to 6 Connected Whole-Task Milestones**:
   - Together they must organically require **>= 75% of the merged cluster's core concepts**.
   - **STRICT ANTI-SPOILER AUDIT**: Scan your draft before saving. Delete any mention of specific function names (`np.where`, `argpartition`, `einsum`, `merge_asof`, `transform`), flags (`keepdims=True`, `np.newaxis`), or intermediate array shapes. State **only** input semantics, desired output semantics, and return type/shape contracts.
3. **2 No-Code "Interview Scenario & Complexity" Questions**:
   - Place in `INTERVIEW_QUESTIONS.md` (for `.py` labs) or two dedicated markdown answer cells at the end of `project.ipynb` (for `.ipynb` labs).
   - Ask the learner to predict an output/bug *without executing code* or derive time/RAM scaling (e.g., *"If `N = 200,000` and `D = 256` in `float32`, how many GB of RAM would naive 3D broadcasting allocate, and why does it OOM?"*).
4. **Opaque Verification Hook Only**:
   - **For `.py` labs**: Instruct the learner to run `uv run pytest <Lab_Dir>/.tests -v`.
   - **For `.ipynb` labs**: Add a 2-line setup import to [grader_core.py](./scripts/grader_core.py) and follow each milestone with **only** a 1-line black-box check cell:
     ```python
     check("M1", your_variable_or_callable)
     ```

## Step 4: Delegate Hidden `.tests/` to an Isolated Subagent (Mandatory)
**Never write reference solutions in the main conversation.** Launch `invoke_subagent` (`TypeName: "self"`, `Role: "Black-Box Test Architect"`):
- Pass the subagent:
  1. The absolute `<Lab_Dir>` path and exact function/variable contracts from `challenge.py` / `project.ipynb`.
  2. The path to `.agents/skills/datawars-project-gen/scripts/grader_core.py` (for `assert_no_loops`, `array_fingerprint`, and `check` integration).
  3. Instructions to verify subtle library edge cases with `context7_context7`.
- The subagent MUST:
  1. Write `<Lab_Dir>/.tests/test_<cluster_id>.py` (or `<Lab_Dir>/.tests/verify_lab.py` exposing `verify_M1`, `verify_M2`, ... for `.ipynb` labs, plus a `test_verify.py` wrapper).
  2. Test **generalization & edge cases**: randomized unseen shapes, `batch_size=1`, `NaN`/`-999` sentinels, non-contiguous transposed inputs (`arr.T`), `not np.shares_memory(out, raw)`, dtype preservation, and `assert_no_loops(...)` where vectorization is required.
  3. Write diagnostic failure messages that explain **which contract/edge-case failed** (*"Failed when batch_size=1: output collapsed to 1D (4,) instead of 2D (1, 4)"*) **without** revealing how to write the fix.
  4. Create a temporary `<Lab_Dir>/.tests/_scratch_ref.py`, run `uv run pytest <Lab_Dir>/.tests` via `run_command` to prove 100% green tests, **delete `_scratch_ref.py`** (and verify via `Test-Path` that `_scratch_ref.py` is gone!), and return **ONLY** test counts and edge-case categories covered—**never** sending reference code in its message.

## Step 5: Hand Off & Update Tracker
1. Update `INTERVIEW_TRACKER.md`: mark `Revision` ✅, `Lab & Tests` ✅, and cluster `Status` as `🟡`.
2. Give the user clickable links to the `revision.md` file(s) and the lab file (`challenge.py` / `project.ipynb`), state the single verification command, and remind them: **read `revision.md`, close it, solve closed-book, and switch to `Claude Opus (High)` or `Gemini 4 Neon (High)` for `"Review & Viva me"` once all checks pass.**
