import json
from datetime import datetime
from pathlib import Path


def generate_json_report(findings, score, level):
    report = {
        "timestamp": datetime.now().isoformat(),
        "total_dependencies": len(findings),
        "risk_score": score,
        "risk_level": level,
        "findings": findings
    }

    Path("reports").mkdir(exist_ok=True)

    with open("reports/report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4)

    print("📄 JSON rapor oluşturuldu: reports/report.json")


def generate_html_report(findings, score, level):
    Path("reports").mkdir(exist_ok=True)

    html_content = f"""
    <html>
    <head>
        <title>SupplyShield Report</title>
        <style>
            body {{ font-family: Arial; padding: 20px; }}
            .high {{ color: red; }}
            .medium {{ color: orange; }}
            .low {{ color: green; }}
            .critical {{ color: darkred; font-weight: bold; }}
        </style>
    </head>
    <body>
        <h1>SupplyShield Security Report</h1>
        <p><b>Risk Score:</b> {score}/100</p>
        <p><b>Risk Level:</b> {level}</p>

        <h2>Findings</h2>
    """

    for f in findings:
        html_content += f"""
        <div>
            <p><b>Package:</b> {f['package']}</p>
            <p><b>Severity:</b> <span class="{f['severity'].lower()}">{f['severity']}</span></p>
            <p><b>Issues:</b> {", ".join(f['issues']) if f['issues'] else "None"}</p>
            <hr>
        </div>
        """

    html_content += """
    </body>
    </html>
    """

    with open("reports/report.html", "w", encoding="utf-8") as f:
        f.write(html_content)

    print("🌐 HTML rapor oluşturuldu: reports/report.html")