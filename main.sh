#!/bin/bash
set -e

# uv sync # --system-site-packages .venv

uv run python -m src.main
uv run python -m src.view
uv run python -m src.xplor
