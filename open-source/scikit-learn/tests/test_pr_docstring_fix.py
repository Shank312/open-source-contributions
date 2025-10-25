# open-source/scikit-learn/tests/test_pr_docstring_fix.py
import os
import sys

sys.path.insert(
    0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)

# noqa E402: test helper adds repo root to sys.path so we can import module
from pr_docstring_fix import normalize_vector  # noqa: E402

import numpy as np


def test_normalize_vector_nonzero():
    v = [3.0, 4.0]
    out = normalize_vector(v)
    assert np.allclose(np.linalg.norm(out), 1.0, atol=1e-8)


def test_normalize_vector_zero():
    v = [0.0, 0.0]
    out = normalize_vector(v)
    assert np.allclose(out, np.array([0.0, 0.0]))


def test_docstring_contains_parameters_and_returns():
    doc = normalize_vector.__doc__ or ""
    assert "Parameters" in doc and "Returns" in doc
