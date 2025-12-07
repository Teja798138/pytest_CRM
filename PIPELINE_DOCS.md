Jenkins Pipeline for API_automation_pytest

Overview
- Declarative `Jenkinsfile` runs tests inside `python:3.11-slim` Docker image.
- Installs dependencies from `requirements.txt`, runs `pytest`, exports JUnit XML report `report.xml`, and archives the artifact.

How to use
1. Add repository to Jenkins as a Pipeline or Multibranch Pipeline.
2. Set pipeline to use `Jenkinsfile` from repository root.
3. Recommended agent: a node with Docker installed (for `docker` agent).

Pipeline parameters
- `PYTEST_MARK` (string): optional pytest marker to pass to `pytest -m` (e.g., `inbox_notification`).
- `CACHE_PIP` (boolean): optional; if you have a mounted pip cache, set to true and mount `~/.cache/pip`.

Environment / Secrets
- Tests call external APIs and require authentication tokens. Provide these as Jenkins credentials or environment variables when needed.
- You can set the following as Jenkins credentials and expose them as env vars in the pipeline if needed:
  - `API_USERNAME`, `API_PASSWORD` for login in `conftest.py` (if you want to avoid hardcoding creds)

Notes & Recommendations
- `conftest.py` currently hardcodes credentials and phone numbers; move them to `config.json` or Jenkins credentials for production use.
- Consider adding a virtualenv wrapper and stricter dependency pinning in `requirements.txt`.

Optional Enhancements
- Add Slack or email notification in `post` steps.
- Cache pip between runs by mounting a cache volume and respecting `CACHE_PIP`.

Commands to run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```
