"""Shared Black-Box Grader & AST Vectorization Enforcer for AI-ML-Learn-And-Practice.

Used by:
1. `.py` labs (imported inside `.tests/test_<cluster>.py` under `uv run pytest`)
2. `.ipynb` labs (exposing `make_checker(lab_dir)` -> `check("M1", value_or_fn)`)
"""

from __future__ import annotations

import ast
import hashlib
import importlib.util
import inspect
import textwrap
from pathlib import Path
from typing import Any, Callable

import numpy as np


def assert_no_loops(
    target: Callable[..., Any] | str | Path,
    *,
    allow_comprehensions: bool = False,
) -> None:
    """Fail with a clear message if `target` uses explicit Python loops (or comprehensions).

    Parameters
    ----------
    target:
        A Python function/class object, raw source string, or path to a `.py` file.
    allow_comprehensions:
        When False (default for pure NumPy/Pandas vectorization milestones),
        list/dict/set comprehensions and generator expressions are also rejected.
    """
    if isinstance(target, Path) or (isinstance(target, str) and Path(target).is_file()):
        source = Path(target).read_text(encoding="utf-8")
        label = Path(target).name
    elif callable(target):
        source = textwrap.dedent(inspect.getsource(target))
        label = getattr(target, "__name__", "submission")
    elif isinstance(target, str):
        source = textwrap.dedent(target)
        label = "submission"
    else:
        raise TypeError(f"Unsupported target type for loop check: {type(target)!r}")

    tree = ast.parse(source)
    banned_loops = (ast.For, ast.AsyncFor, ast.While)
    banned_comps = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)

    for node in ast.walk(tree):
        if isinstance(node, banned_loops):
            kind = type(node).__name__.lower()
            raise AssertionError(
                f"Vectorization contract violated in `{label}` (line {node.lineno}): "
                f"explicit Python `{kind}` loop detected. Solve using vectorized array/table operations."
            )
        if not allow_comprehensions and isinstance(node, banned_comps):
            kind = type(node).__name__
            raise AssertionError(
                f"Vectorization contract violated in `{label}` (line {node.lineno}): "
                f"`{kind}` iterates in Python space. Use native vectorized operations instead."
            )


def array_fingerprint(arr: Any, *, decimals: int = 4, salt: str = "aiml-v1") -> str:
    """Return a 16-char salted SHA-256 hex digest of a numeric/boolean array's values & shape.

    Normalizes `-0.0` to `0.0` and encodes `NaN` locations explicitly so identical mathematical
    outputs produce identical digests without exposing expected formulas.
    """
    a = np.asarray(arr)
    h = hashlib.sha256()
    h.update(f"{salt}|shape={a.shape}|ndim={a.ndim}|".encode("utf-8"))

    if np.issubdtype(a.dtype, np.bool_) or np.issubdtype(a.dtype, np.integer):
        h.update(np.ascontiguousarray(a.astype(np.int64)).tobytes())
    else:
        af = a.astype(np.float64, copy=True)
        nan_mask = np.isnan(af)
        inf_pos = np.isposinf(af)
        inf_neg = np.isneginf(af)
        clean = np.where(nan_mask | inf_pos | inf_neg, 0.0, af)
        rounded = np.round(clean, decimals=decimals) + 0.0  # canonicalize -0.0 -> +0.0
        h.update(np.ascontiguousarray(rounded).tobytes())
        h.update(np.ascontiguousarray(nan_mask).tobytes())
        h.update(np.ascontiguousarray(inf_pos).tobytes())
        h.update(np.ascontiguousarray(inf_neg).tobytes())

    return h.hexdigest()[:16]


def make_checker(lab_dir: str | Path) -> Callable[..., None]:
    """Return an opaque `check(milestone_id, *args, **kwargs)` runner for `.ipynb` labs.

    Loads `<lab_dir>/.tests/verify_lab.py` dynamically and dispatches to `verify_<milestone_id>`,
    keeping reference computations isolated from the notebook's global namespace.
    """
    verify_path = Path(lab_dir).resolve() / ".tests" / "verify_lab.py"

    def check(milestone_id: str, *args: Any, **kwargs: Any) -> None:
        if not verify_path.exists():
            raise FileNotFoundError(
                f"Hidden test suite not found at {verify_path}. Ask the agent to generate `.tests/verify_lab.py`."
            )
        spec = importlib.util.spec_from_file_location("_hidden_verify_lab", verify_path)
        if spec is None or spec.loader is None:
            raise RuntimeError("Could not load hidden verification module.")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)

        fn_name = f"verify_{milestone_id}"
        verifier = getattr(mod, fn_name, None)
        if verifier is None:
            raise ValueError(f"Unknown milestone `{milestone_id}` (expected `{fn_name}` in verifier).")

        try:
            verifier(*args, **kwargs)
        except AssertionError as exc:
            print(f"❌ [{milestone_id}] Failed: {exc}")
            raise
        else:
            print(f"✅ [{milestone_id}] Passed all black-box contract & edge-case checks!")
        finally:
            del mod

    return check
