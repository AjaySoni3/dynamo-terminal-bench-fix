import json
from pathlib import Path


def test_report_exists():
    """Verifies criterion 1: the file /app/report.json exists and is non-empty."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_valid_json():
    """Verifies criterion 1: the file contains valid JSON with the expected keys."""
    report = json.loads(Path("/app/report.json").read_text())
    assert isinstance(report, dict), "report.json is not a JSON object"
    assert "total_requests" in report, "missing total_requests"
    assert "unique_ips" in report, "missing unique_ips"
    assert "top_path" in report, "missing top_path"


def test_total_requests():
    """Verifies criterion 2: total_requests equals the number of non-empty lines in the log."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report["total_requests"] == 6, f"expected 6, got {report['total_requests']}"


def test_unique_ips():
    """Verifies criterion 3: unique_ips equals the number of distinct IP addresses."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report["unique_ips"] == 3, f"expected 3, got {report['unique_ips']}"


def test_top_path():
    """Verifies criterion 4: top_path equals the most frequent request path in the log."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report["top_path"] == "/index.html", f"expected /index.html, got {report['top_path']}"
