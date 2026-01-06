from datetime import datetime

def generate_report(artifacts, timeline, recovered):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_path = f"reports/forensic_report_{timestamp}.md"

    with open(report_path, "w") as report:
        report.write("# Digital Forensics Investigation Report\n\n")
        report.write(f"Generated: {datetime.now()}\n\n")

        report.write("## Suspicious Artifacts\n")
        for a in artifacts:
            if a["suspicious"]:
                report.write(f"- {a['filename']} ({a['reason']})\n")

        report.write("\n## Timeline of Events\n")
        for event in timeline:
            report.write(
                f"- {event['timestamp']}: {event['event']} - {event['filename']}\n"
            )

        report.write("\n## Recovered Files\n")
        for r in recovered:
            report.write(
                f"- {r['original_path']} -> {r['recovered_path']}\n"
            )

    return report_path