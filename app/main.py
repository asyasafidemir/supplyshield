from app.parser import parse_requirements_file
from app.scanner import scan_dependencies
from app.scoring import calculate_risk_score
from app.report import generate_json_report, generate_html_report


def main():
    print("SupplyShield çalışıyor 🚀")

    req_path = "samples/vulnerable_project/requirements.txt"

    try:
        dependencies = parse_requirements_file(req_path)
    except FileNotFoundError as error:
        print(f"Hata: {error}")
        return

    print(f"\nToplam bağımlılık sayısı: {len(dependencies)}\n")

    for dep in dependencies:
        print("-------------")
        print(f"Paket adı   : {dep.name}")
        print(f"Operatör    : {dep.operator}")
        print(f"Sürüm       : {dep.version}")
        print(f"Ham satır   : {dep.raw_line}")

    print("\n🔍 Güvenlik Analizi:\n")

    findings = scan_dependencies(dependencies)

    for finding in findings:
        print("-------------")
        print(f"Paket      : {finding['package']}")
        print(f"Severity   : {finding['severity']}")
        print(
            f"Issues     : {', '.join(finding['issues']) if finding['issues'] else 'None'}"
        )

    print("\n📊 Genel Risk Skoru:\n")

    score, level = calculate_risk_score(findings)

    print(f"Toplam Risk Skoru : {score}/100")
    print(f"Risk Seviyesi     : {level}")

    generate_json_report(findings, score, level)
    generate_html_report(findings, score, level)


if __name__ == "__main__":
    main()