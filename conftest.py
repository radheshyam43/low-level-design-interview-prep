"""Lets the tests import from every topic's code/ folder.

Tests import code files by name, so every file name must be unique across
the repo. Two files with the same name would hide each other, so stop early.
"""

import sys
from collections import Counter
from pathlib import Path

folders = sorted(Path(__file__).parent.glob("0*/**/code"))
names = Counter(file.name for folder in folders for file in folder.glob("*.py"))
duplicates = sorted(name for name, seen in names.items() if seen > 1)
if duplicates:
    raise RuntimeError(f"Code file names must be unique: {', '.join(duplicates)}")

for folder in folders:
    sys.path.insert(0, str(folder))
