from app.models import Dependency
from app.scanner import scan_dependencies


def test_scan_missing_version():
    deps = [
        Dependency(name="requests", operator=None, version=None, raw_line="requests")
    ]

    findings = scan_dependencies(deps)

    assert len(findings) == 1
    assert findings[0]["severity"] == "HIGH"
    assert "Missing version (unpinned dependency)" in findings[0]["issues"]


def test_scan_unpinned_version():
    deps = [
        Dependency(name="flask", operator=">=", version="2.0", raw_line="flask>=2.0")
    ]

    findings = scan_dependencies(deps)

    assert len(findings) == 1
    assert findings[0]["severity"] == "MEDIUM"
    assert "Unpinned version detected" in findings[0]["issues"]


def test_scan_suspicious_package():
    deps = [
        Dependency(
            name="some-unknown-package",
            operator=None,
            version="*",
            raw_line="some-unknown-package*"
        )
    ]

    findings = scan_dependencies(deps)

    assert len(findings) == 1
    assert findings[0]["severity"] == "CRITICAL"
    assert "Suspicious package name" in findings[0]["issues"]