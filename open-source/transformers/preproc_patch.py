# open-source/transformers/preproc_patch.py
def preprocess_text(text):
    """
    Lightweight text preprocessing helper for tokenization.

    Returns a list of whitespace-separated tokens after stripping surrounding
    whitespace and lowercasing. If text is None, returns an empty list.
    """
    if text is None:
        return []
    text = text.strip()
    if text == "":
        return []
    return text.lower().split()
