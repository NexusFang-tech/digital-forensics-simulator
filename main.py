from ingest import ingest_evidence
from artifacts import extract_artifacts
from timeline import build_timeline
from recovery import recover_files
from report import generate_report

def main():
    print("[*] Ingesting evidence...")
    evidence = ingest_evidence("evidence/")
    print("[*] Extracting artifacts...")
    artifacts = extract_artifacts(evidence)
    print("[*] Building timeline...")
    timeline = build_timeline(artifacts)
    print("[*] Recovering suspicious files...")
    recovered = recover_files(artifacts)
    print("[*] Generating forensic report...")
    report_path = generate_report(artifacts, timeline, recovered)
    print(f"[+] Report generated: {report_path}")

    print(f"[+] Investigation complete")
    print(f"[+] Report saved to: {report_path}")

if __name__ == "__main__":
    main()