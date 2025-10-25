# open-source/scikit-learn/pr_docstring_fix.py
def normalize_vector(v):
    """
    Normalize a numeric vector to unit L2 norm.

    Parameters
    ----------
    v : array-like of shape (n,)
        Input vector to be normalized. Must contain numeric values.

    Returns
    -------
    ndarray of shape (n,)
        The input vector scaled to have L2 norm 1. If the input is all zeros,
        returns the original array of zeros.
    """
    import numpy as np
    arr = np.asarray(v, dtype=float)
    norm = np.linalg.norm(arr)
    if norm == 0:
        return arr
    return arr / norm
