# Text validation

Run `python tools/text_checks.py` from the repository root to report trailing whitespace and missing final newlines in top-level HTML pages.

Run `python -m unittest discover -s tests` to execute the regression suite.

The text checker reports issues without modifying files. Review each reported line before editing, especially where whitespace is intentional.
