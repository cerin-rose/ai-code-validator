"""Reads check outcomes and bandit/npm-audit JSON, writes reports/summary.md."""

import json
import os
from pathlib import Path

REPORTS = Path("reports")
REPORTS.mkdir(exist_ok=True)


def status(outcome: str) -> str:
    return "PASS" if outcome == "success" else "FAIL"


def bandit_severity(report_path: Path) -> tuple[int, int, int]:
    """Returns (high, medium, low) issue counts."""
    if not report_path.exists():
        return 0, 0, 0
    data = json.loads(report_path.read_text())
    metrics = data.get("metrics", {}).get("_totals", {})
    return (
        int(metrics.get("SEVERITY.HIGH", 0)),
        int(metrics.get("SEVERITY.MEDIUM", 0)),
        int(metrics.get("SEVERITY.LOW", 0)),
    )


def npm_audit_vulns(report_path: Path) -> dict:
    """Returns vulnerability counts by severity."""
    if not report_path.exists():
        return {}
    data = json.loads(report_path.read_text())
    return data.get("metadata", {}).get("vulnerabilities", {})


ruff = status(os.environ.get("RUFF_EXIT", "failure"))
eslint = status(os.environ.get("ESLINT_EXIT", "failure"))
pytest_ = status(os.environ.get("PYTEST_EXIT", "failure"))

bandit_high, bandit_med, bandit_low = bandit_severity(REPORTS / "bandit.json")
bandit_status = "PASS" if bandit_high == 0 else "FAIL"

npm_vulns = npm_audit_vulns(REPORTS / "npm_audit.json")
npm_critical = npm_vulns.get("critical", 0) + npm_vulns.get("high", 0)
npm_status = "PASS" if npm_critical == 0 else "FAIL"

overall = "PASS" if all(s == "PASS" for s in [ruff, eslint, pytest_, bandit_status, npm_status]) else "FAIL"

summary = f"""# AI Code Validation Report

| Check | Tool | Result |
|-------|------|--------|
| Python Lint | Ruff | {ruff} |
| JS Lint | ESLint | {eslint} |
| Tests | pytest | {pytest_} |
| Python Security | Bandit | {bandit_status} (H:{bandit_high} M:{bandit_med} L:{bandit_low}) |
| JS Security | npm audit | {npm_status} (critical+high: {npm_critical}) |

## Overall: {overall}
"""

print(summary)
(REPORTS / "summary.md").write_text(summary)
