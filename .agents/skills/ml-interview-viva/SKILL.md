---
name: ml-interview-viva
description: >-
  Audits a completed Cluster Lab (.py or .ipynb) for correctness, idiomatic
  vectorization, memory/time complexity, and leakage, then conducts a 3-question
  Staff-bar AI/ML Technical Interview Viva and updates INTERVIEW_TRACKER.md and
  the Weak-Spot Ledger. Use when the user says "Review & Viva me", "Viva me on
  <Cluster-ID>", or submits a completed lab for review.
---

# AI/ML Code Audit & Socratic Interview Viva Skill

Passing `pytest` or `check()` is only **half** of finishing a cluster. Do **not** mark a cluster `✅ Completed` until the learner passes both the code audit and the 3-question Interview Viva.

## Phase 1: Empirical Execution & Deep Code Audit
1. **Run the Hidden Tests Yourself**:
   - Execute `uv run pytest <Lab_Dir>/.tests -v` (or run the hidden verifier against their notebook outputs). Never assume tests pass without running them.
   - Read the learner's entire submission (`challenge.py` / `project.ipynb`) **and** their written answers to the 2 No-Code Scenario/Complexity questions.
   - If any test is failing or any milestone/scenario answer is missing, point out the failing contract/symptom Socratic-style (without writing the fix) and pause the Viva until all tests pass.
2. **Deliver a Crisp Staff-Engineer Code Review (even on 100% passing code)**:
   - **Time & Peak Memory Complexity**: Flag hidden extra copies (e.g., `arr[mask][:, j]` making two copies instead of one, unnecessary `.copy()`, or `O(N²)` intermediate allocations).
   - **Numerical & ML Hygiene**: Check float tolerances, zero-division/empty-slice guards, `NaN` propagation, Pandas 3.x Copy-on-Write idioms, and strict train/validation isolation.
   - **DataWars-Style Decision Comparison**: Briefly contrast their approach against the cleanest production alternative (when theirs wins vs. when an alternative wins).
   - **Grade the 2 Written Scenario Questions**: Critique accuracy and precision of their complexity/failure-mode reasoning.

## Phase 2: The 3-Question AI/ML Technical Interview Viva
In the **same response** after the code audit, pose **3 sharp follow-up questions** grounded directly in the code they wrote (and pause for their reply):

1. **Q1 — Scale & Systems Bottleneck**: Push `N`, `D`, cardinality, or batch size by `1000x`. Ask what breaks first (RAM, cache contiguity, latency, `int32`/`float32` precision) and how they would redesign that line.
2. **Q2 — Silent Failure / Adversarial Input**: Present a realistic degenerate input (constant feature column `std=0`, all-`NaN` group, unseen category at inference, duplicate entity across CV folds, tied distances, extreme logits) and ask them to trace what their exact implementation currently outputs.
3. **Q3 — Algorithmic / Mathematical Trade-off**: Connect the code back to ML theory (e.g., *"Why does subtracting row-max before `exp()` leave Softmax invariant mathematically while fixing `float32` overflow, and why do we still prefer `logsumexp` for Cross-Entropy?"*).

## Phase 3: Evaluate Viva, Update `Weak-Spot Ledger` & Rotate Chat
Once the learner replies to Q1–Q3:
1. Give concise, high-signal feedback on each of their 3 answers (filling any gaps clearly).
2. Update `INTERVIEW_TRACKER.md`:
   - Mark `Viva` as `✅` and cluster `Status` as `✅`.
   - **Update the `Weak-Spot Ledger`**:
     - Any concept where they needed multiple hints, had a non-trivial audit flaw, or fumbled a Viva question gets added as an `Active` row with a specific `Target Re-Test Cluster`.
     - If this cluster tested an existing `Active` row from the `Weak-Spot Ledger` and they nailed it cleanly, update that row's status to `✅ Resolved`.
3. Close with a 2-line wrap-up: suggest committing the completed cluster to Git and **archiving this chat / starting a fresh conversation** (on `Gemini 4 Carbon (Medium)` or `Claude Sonnet 5.5 (Medium)`) for the next `Cluster ID`.
