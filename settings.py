"""Project-wide settings.

``PARENT_PROJECT_PATH`` is the repository root; business code joins it with
``source_tmp/...`` to build working directories for downloaded/parsed files.
"""

from pathlib import Path

PARENT_PROJECT_PATH = Path(__file__).resolve().parent
