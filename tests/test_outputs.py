import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    with REPORT.open() as f:
        return json.load(f)


def test_total_requests():
    """Success criterion 1: report.json contains the correct total_requests value."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 2: report.json contains the correct unique_ips value."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: report.json contains the correct top_path value."""
    report = load_report()
    assert report["top_path"] == "/index.html"