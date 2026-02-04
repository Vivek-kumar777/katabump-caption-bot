Deployment instructions for KataBump / similar hosts

1. Set environment variables
   - TELEGRAM_TOKEN: your telegram bot token (do not commit this to the repository)

2. Startup command (recommended)
   - bash -lc "pip install -r requirements.txt && python -u app.py"
   - Or: bash -lc "./start.sh"
   - If the platform asks for a filename: use `app.py`

3. Runtime
   - Choose a Python runtime/image (e.g., python:3.11-slim).

4. Notes
   - The app will exit early if TELEGRAM_TOKEN is missing or invalid to avoid accidental token leaks.
   - Use `.env` only for local development. Add `.env` to `.gitignore` (already added).
