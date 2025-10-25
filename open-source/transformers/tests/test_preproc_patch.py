# open-source/transformers/tests/test_preproc_patch.py
import os
import sys

sys.path.insert(
    0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)

from preproc_patch import preprocess_text  # noqa: E402


def test_preprocess_none():
    assert preprocess_text(None) == []


def test_preprocess_empty_spaces():
    assert preprocess_text("    ") == []


def test_preprocess_strip_and_lower():
    assert preprocess_text("  Hello WORLD  ") == ["hello", "world"]
