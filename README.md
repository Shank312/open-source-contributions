cat > README.md <<'MD'
# 🧠 Open Source Contributions by Shank312

This repository documents my **open-source contributions** across major AI/ML libraries such as **scikit-learn**, **Transformers**, and **PyTorch Lightning**.

Each branch represents a **real contribution** (fix, doc improvement, or example enhancement).  
All code passes **pytest** and **flake8**, ensuring quality, readability, and compliance with project standards.

---

## 📂 Contribution Summary

| Branch | Description | Status |
|---------|--------------|--------|
| [`fix/transformers-preproc-bug`](https://github.com/Shank312/open-source-contributions/tree/fix/transformers-preproc-bug) | Fixed a preprocessing bug in Transformers + added unit tests | ✅ Complete |
| [`fix/sklearn-docstring`](https://github.com/Shank312/open-source-contributions/tree/fix/sklearn-docstring) | Improved docstring for `normalize_vector` + added tests | ✅ Complete |
| [`docs/pl-readme-example`](https://github.com/Shank312/open-source-contributions/tree/docs/pl-readme-example) | Improved README example for PyTorch Lightning | ✅ Complete |

---

## 🧪 Local Testing

To reproduce the tests locally:

```bash
python -m venv .venv
source .venv/Scripts/activate     # (Windows)
pip install pytest flake8 numpy

🧱 Repository Structure:
open-source/
├── scikit-learn/
│   ├── pr_docstring_fix.py
│   └── tests/
│       └── test_pr_docstring_fix.py
├── transformers/
│   ├── preproc_patch.py
│   └── tests/
│       └── test_preproc_patch.py
└── pytorch_lightning/
    └── README_example.md


🌍 Author

Shankar Kumar (Shank312)
AI/ML Engineer & Open Source Contributor
📧 GitHub Profile -- https://github.com/Shank312


🧩 Next Steps:

 Get these PRs merged upstream into the official repos.

 Continue contributing to scikit-learn, transformers, pytorch-lightning.

 Automate contribution verification via GitHub Actions.
pytest -q
flake8 open-source/
