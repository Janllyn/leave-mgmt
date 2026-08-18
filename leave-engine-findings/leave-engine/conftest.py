"""Make the project root importable when running bare `pytest`.

`python -m app.seed` works because -m puts the current directory on sys.path.
Plain `pytest` does not, so `from app.db import ...` fails on a clean checkout.
`pythonpath = .` in pytest.ini covers pytest >= 7; this file is the belt-and-
braces version that works on any pytest, and keeps rootdir detection stable.
"""

import sys
from pathlib import Path

ROOT = str(Path(__file__).parent.resolve())
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
