#!/usr/bin/env bash
set -e

# Install dependencies (idempotent) and run the app
pip install -r requirements.txt

# Run main.py (Flask keeps the process alive)
python -u main.py
