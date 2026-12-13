---
name: ml-revision-notes
description: >-
  Creates or upgrades modular, interview-grade revision.md files and persistent
  Dual-Save SVG + standalone interactive HTML playgrounds for Data Science,
  Mathematics, Classical ML, and Deep Learning modules. Use whenever preparing a
  module or cluster's revision material or when the user asks for an interactive
  math/tensor visualization saved to their notes.
---

# ML Revision Notes & Persistent Visual Playground Skill

Author condensed, high-signal `revision.md` files for someone **revising for AI/ML Engineer interviews**—not a beginner tutorial, and **never** a copy-paste recipe book that spoils the upcoming Cluster Lab.

## Step 1: Ground Against Current Library Docs & Syllabus
1. Check `INTERVIEW_TRACKER.md` to see which Cluster Lab consumes this module so you **do not** include copy-paste code snippets that directly solve that cluster's milestones.
2. If you need a detailed topic checklist from earlier curriculum planning, you may inspect `C:/Users/Shivansh Gupta/OneDrive/Desktop/Python-Tutorials/.kiro/steering/` read-only.
3. For library modules (`NumPy 2.5+`, `Pandas 3.1+`, `Scikit-Learn 1.10+`, `PyTorch`), query `context7_context7` (`resolve-library-id` -> `query-docs`) to confirm current signatures, deprecations (e.g., Pandas 3.x Copy-on-Write always active, Arrow-backed strings default, `np.random.default_rng` over global `seed`), and edge behaviors.

## Step 2: Required Structure of Every `revision.md`
Save to `<Track>/Module_XX_<Topic>/revision.md`:

1. **Title & Interview One-Liner**: What this module covers and where it shows up in real ML systems & interviews.
2. **Under-the-Hood Mental Model (5–12 lines)**:
   - Never skip the *why*. Explain the underlying mechanics that make 10 rules collapse into 1 intuition (e.g., an `ndarray` is `(data_ptr, dtype, shape, strides)` -> immediately explains views vs copies, `.T`, and `C_CONTIGUOUS`; or Ridge/Lasso -> constrained level-sets hitting elliptical MSE contours).
3. **Core Primitives / Concepts**:
   - Concise explanation + minimal illustrative syntax + key parameters + **Time/Memory Complexity** where relevant.
   - Comparison tables for lookalike operations (`ravel` vs `flatten`, `agg` vs `transform`, `solve` vs `inv`, `ROC-AUC` vs `PR-AUC`).
4. **Silent Failure & Interview Traps (Mandatory — 3 to 5 items)**:
   - Highlight bugs that **do not raise an exception** yet silently corrupt results: e.g., `(N, 1) - (N,)` creating an `(N, N)` outer matrix; `arr == np.nan` returning all `False`; `exp(logits)` overflowing `float32`; fitting a scaler before splitting folds; forgetting `.shift(1)` before `.rolling()`.
5. **30-Second Cheat Sheet**: Compact scan table at the bottom.

**Anti-Spoiler Rule**: Do **NOT** include a `"Quick Patterns"` section with pre-baked ML recipes (like pairwise Euclidean distance, Z-score normalization, or Softmax) when the learner is expected to derive and implement them in the Cluster Lab. Teach the building blocks, let the learner synthesize them in the lab.

## Step 3: Dual-Save Visuals (`SVG` + Offline Interactive `HTML`)
Whenever a concept involves geometric, spatial, or tensor-shape intuition (e.g., *matrix transformations, eigenvectors/SVD, gradient descent & Hessian conditioning, probability distributions/KL divergence, 3D broadcasting, bias-variance/ROC thresholds*):

1. **Create `<Module_Dir>/visuals/<concept>.svg`**:
   - Clean, readable static vector diagram (`font-size >= 12px`, high-contrast strokes that read clearly on both dark and light Markdown previews) and embed it directly in `revision.md`:
     ```markdown
     ![Concept Diagram](./visuals/<concept>.svg)
     ```
2. **Create `<Module_Dir>/visuals/<concept>_lab.html`**:
   - Use [standalone_playground_template.html](./resources/standalone_playground_template.html) so the file works **100% offline forever** (pure vanilla JS + `<canvas>` or `<svg>`, zero external CDNs required, automatic dark/light OS theme support) even if the chat is deleted.
   - Link it right below the SVG in `revision.md`:
     ```markdown
     Interactive Playground: [Open `<concept>_lab.html`](./visuals/<concept>_lab.html) *(open in browser or IDE Live Preview)*
     ```
3. **Optional Live Chat Preview**:
   - If the user asked to see/interact with the visualization in chat right now, *also* follow the built-in `generative_ui` skill to drop a chat-styled artifact copy into the conversation's artifact directory and render `<agent-embed>`. Never rely on the chat artifact alone—the repo's `visuals/` folder is the permanent home.
