# AI & ML — Revision, Whole-Task Labs & Interview Readiness

A structured, **DataWars- & live-coding-inspired** AI/ML engineering workspace covering **NumPy**, **Pandas 3.x**, **Mathematical Foundations (Linear Algebra, Calculus, Probability & Statistics)**, **EDA & Feature Engineering**, **Classical ML (From-Scratch + GBDTs)**, **Model Evaluation & Interpretability**, and **PyTorch / Modern AI Engineering**.

---

## Architecture Highlights

- **Modular First-Principles Revision (`revision.md` + `visuals/`)**:
  - Fast, night-before-interview refresher sheets focused on under-the-hood mechanics (memory strides, asymptotic complexity, numerical stability, leakage traps).
  - **Dual-Save Math/Tensor Visuals**: Static `.svg` diagrams embedded inline + 100% offline standalone interactive `.html` playgrounds (`visuals/*_lab.html`).
- **Merged Whole-Task Cluster Labs (`.py` & `.ipynb`)**:
  - Instead of isolated 1-line syntax drills, related modules merge into **24 Failure-Mode-First Cluster Labs** tracked in [INTERVIEW_TRACKER.md](./INTERVIEW_TRACKER.md).
  - **50/50 Hybrid Medium**: `.py` + `pytest` for algorithmic & ML-from-scratch live-coding prep; `.ipynb` + black-box `check()` for investigative wrangling, EDA, and model diagnostics.
- **Zero-Spoiler Black-Box Validation & Staff-ML Viva**:
  - Hidden test suites (`.tests/`) are authored and `uv run pytest`-verified by an isolated subagent—checking unseen randomized inputs, edge cases, memory-sharing contracts, and AST loop bans without leaking expected formulas.
  - Every cluster closes with a **3-question AI/ML Technical Interview Viva** and feeds a **Weak-Spot Ledger** for spaced-repetition reinjection.

---

## Daily Workflow (Antigravity)

> **Rule:** `1 Cluster Lab = 1 Fresh Chat` (persistent state lives in [INTERVIEW_TRACKER.md](./INTERVIEW_TRACKER.md) and [AGENTS.md](./AGENTS.md)).

1. **Start a Cluster** *(Model: `Gemini 4 Carbon (Medium)` or `Claude Sonnet 5.5 (Medium)`)*:
   ```text
   Start NP-C1
   ```
2. **Solve Closed-Book & Run Black-Box Checks**:
   ```powershell
   uv run pytest NumPy/Labs/NP-C1_<slug>/.tests -v
   ```
   *(Or run `check("M1", ...)` cells inside `.ipynb` labs using the `.venv` kernel.)*
3. **Code Audit & Mock Interview Viva** *(Switch Model to `Claude Opus (High)` or `Gemini 4 Neon (High)`)*:
   ```text
   Review & Viva me
   ```
