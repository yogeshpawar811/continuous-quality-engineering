# Continuous Quality Engineering

Verified [run 18](https://github.com/yogeshpawar811/continuous-quality-engineering/actions/runs/49138190861): 163 passed, 100% quality-module statement coverage, no known dependency vulnerabilities, k6 14,552 local health requests with p95 1.82 ms and zero errors. Gitleaks, Trivy filesystem, Ruff and Bandit passed. These are synthetic local results, not production capacity or security certification.

## Run
Install requirements.lock with Python 3.12, install Chromium, start uvicorn app.main:app, create reports/, run pytest with JUnit and coverage XML, run scripts.measure, pip-audit with JSON output, and scripts.release. See workflow for exact commands. Docker Compose serves the dashboard; not independently tested.

## History and governance
SQLite records run decisions and test outcomes. Main-branch CI restores and saves versioned caches; cache eviction can lose history, and concurrent pending jobs may be replaced by GitHub. Cross-run restore requires verification. Mixed outcomes are investigation candidates, not proof of flakiness. Git diff selection is advisory; full regression still runs. Trivy scans filesystem, not container images. Lockfile pins versions but not hashes. No production deployment.
