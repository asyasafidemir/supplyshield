from typing import List, Dict
from app.models import Dependency


def scan_dependencies(dependencies: List[Dependency]) -> List[Dict]:
    findings = []

    for dep in dependencies:
        issues = []
        severity = "LOW"

        # 1. INVALID satır
        if dep.name == "INVALID":
            issues.append("Invalid dependency format")
            severity = "HIGH"

        # 2. Version yok
        elif dep.operator is None and dep.version is None:
            issues.append("Missing version (unpinned dependency)")
            severity = "HIGH"

        # 3. Unpinned version
        elif dep.operator != "==":
            issues.append("Unpinned version detected")
            severity = "MEDIUM"

        # 4. Wildcard kontrolü
        if dep.version and "*" in dep.version:
            issues.append("Wildcard version detected")
            severity = "HIGH"

        # 5. Şüpheli paket adı (basit kontrol)
        if "unknown" in dep.name:
            issues.append("Suspicious package name")
            severity = "CRITICAL"

        findings.append({
            "package": dep.name,
            "version": dep.version,
            "issues": issues,
            "severity": severity
        })

    return findings