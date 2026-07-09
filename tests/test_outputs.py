import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")


def _expected():
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_saved():
    """instruction.md criterion: 'save your findings' -> /app/report.json exists and is valid JSON."""
    report = _load_report()
    assert isinstance(report, dict)


def test_total_requests_correct():
    """instruction.md criterion: total_requests -> matches the number of log lines in access.log."""
    expected_total, _, _ = _expected()
    report = _load_report()
    assert report.get("total_requests") == expected_total, (
        f"expected total_requests={expected_total}, got {report.get('total_requests')}"
    )


def test_unique_ips_correct():
    """instruction.md criterion: unique_ips -> matches distinct client IPs in access.log."""
    _, expected_ips, _ = _expected()
    report = _load_report()
    assert report.get("unique_ips") == expected_ips, (
        f"expected unique_ips={expected_ips}, got {report.get('unique_ips')}"
    )


def test_top_path_correct():
    """instruction.md criterion: top_path -> the most frequently requested path in access.log."""
    _, _, expected_top = _expected()
    report = _load_report()
    assert report.get("top_path") == expected_top, (
        f"expected top_path={expected_top!r}, got {report.get('top_path')!r}"
    )