🛡️ SupplyShield

Software Supply Chain Security Analysis Tool

📌 Overview

SupplyShield is a lightweight security tool developed to analyze software dependencies and detect potential risks in the software supply chain.

Modern applications rely heavily on third-party libraries, which may introduce vulnerabilities such as:
	•	Malicious package injection
	•	Dependency confusion attacks
	•	Uncontrolled version updates
	•	Compromised dependencies

This tool helps identify such risks automatically.

🎯 Project Purpose

The main objective of this project is to:
	•	Analyze dependency files
	•	Detect insecure usage patterns
	•	Evaluate risk levels
	•	Generate structured security reports

⚙️ Features
	•	✔ Dependency parsing (requirements.txt)
	•	✔ Unpinned version detection
	•	✔ Missing version detection
	•	✔ Wildcard version detection
	•	✔ Suspicious package detection
	•	✔ Risk scoring system
	•	✔ JSON report generation
	•	✔ HTML report generation
	•	✔ CLI support
	•	✔ Unit testing with pytest

🏗️ Project Structure
supplyshield/
│
├── app/
│   ├── main.py
│   ├── parser.py
│   ├── scanner.py
│   ├── scoring.py
│   ├── report.py
│   └── models.py
│
├── tests/
│   ├── test_parser.py
│   ├── test_scanner.py
│   └── test_scoring.py
│
├── samples/
│   ├── safe_project/
│   └── vulnerable_project/
│
├── reports/
├── requirements.txt
├── README.md
└── pytest.ini

Follow these steps to run the project:
git clone https://github.com/asyasafidemir/supplyshield.git
cd supplyshield

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt

▶ Run the tool
python -m app.main --path samples/vulnerable_project/requirements.txt

🧪 Run tests
pytest -v

▶️ Usage
Analyze vulnerable project
python -m app.main --path samples/vulnerable_project/requirements.txt
Analyze safe project
python -m app.main --path samples/safe_project/requirements.txt

🔍 Example Output
🔍 Güvenlik Analizi:

-------------
Paket      : flask
Severity   : MEDIUM
Issues     : Unpinned version detected

-------------
Paket      : requests
Severity   : HIGH
Issues     : Missing version (unpinned dependency)

-------------
Paket      : some-unknown-package
Severity   : CRITICAL
Issues     : Suspicious package name

📊 Risk Scoring

Each dependency is evaluated and assigned a severity level:
Severity    Score
LOW            5
MEDIUM        15
HIGH          25
CRITICAL      40

Final risk score is normalized to a 0–100 scale:
	•	0–20 → LOW
	•	21–50 → MEDIUM
	•	51–80 → HIGH
	•	81–100 → CRITICAL

📄 Reports

After running the tool, reports are generated automatically:
JSON Report
reports/report.json

HTML Report
reports/report.html

🧪 Running Tests
pytest -v

⚠️ Limitations
	•	Only supports requirements.txt
	•	No real-time CVE scanning
	•	Limited detection rules
	•	No transitive dependency analysis

🔮 Future Improvements
	•	CVE database integration
	•	Docker image scanning
	•	SBOM generation
	•	CI/CD integration
	•	Dependency graph analysis

📈 Performance
	•	Fast execution
	•	Low memory usage
	•	Lightweight design

📌 Conclusion

SupplyShield demonstrates how simple validation mechanisms can significantly improve software supply chain security.

The project provides a practical, lightweight approach to detecting dependency-related risks.
