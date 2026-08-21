#!/usr/bin/env bash
# Idempotent dependency setup for the LAP file-parse FastAPI service.
set -euo pipefail

cd "$(dirname "$0")/.."

# The default image ships python3 but not the venv module; install it once.
if ! python3 -c "import ensurepip" >/dev/null 2>&1; then
  sudo apt-get update -qq
  sudo apt-get install -y -qq python3-venv
fi

# Create the virtualenv only if it does not already exist.
if [ ! -x .venv/bin/python ]; then
  python3 -m venv .venv
fi

# shellcheck disable=SC1091
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
