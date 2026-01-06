# Digital Forensics Simulator (Python)

## Overview
The Digital Forensics Simulator is a Python-based project designed to simulate core Digital Forensics and Incident Response (DFIR) activities. It demonstrates how forensic analysts ingest evidence, identify suspicious artifacts, reconstruct timelines, recover files, and produce professional investigation reports — all while maintaining forensic integrity.

This project is intended for **educational and portfolio purposes** and does not perform real malware execution or disk manipulation.

---

## Learning Objectives
This project reinforces the following cybersecurity and DFIR concepts:

- Evidence handling and integrity (hashing, read-only analysis)
- Artifact identification and triage
- Timeline reconstruction
- Suspicious file recovery (simulation)
- Forensic reporting
- Incident response workflow alignment

---

## Project Features

- **Evidence Ingestion**
  - Recursively processes evidence directories
  - Calculates SHA-256 hashes
  - Collects file metadata (timestamps, size)

- **Artifact Analysis**
  - Identifies suspicious file types (e.g., executables, scripts)
  - Detects double extensions commonly used in malware

- **Timeline Reconstruction**
  - Builds a chronological event timeline
  - Highlights suspicious activity

- **File Recovery Simulation**
  - Safely copies suspicious files to a recovery directory
  - Prevents execution or modification of original evidence

- **Forensic Reporting**
  - Generates a professional Markdown investigation report
  - Includes findings, timelines, and recovered artifacts

---

## Project Structure

digital-forensics-simulator/
├── main.py
├── ingest.py
├── artifacts.py
├── timeline.py
├── recovery.py
├── report.py
├── README.md
│
├── evidence/
│ └── disk_image/
├── recovered_files/
└── reports/

yaml
Copy code

---

## How It Works

1. Evidence files are placed into `evidence/disk_image`
2. The tool ingests and hashes files without modifying them
3. Suspicious artifacts are identified
4. A forensic timeline is generated
5. Suspicious files are safely recovered
6. A detailed forensic report is produced

---

## How to Run

### Requirements
- Python 3.10+
- No external libraries required

### Execution

From the project root directory:

```bash
python main.py
Example Output
text
Copy code
[*] Ingesting evidence...
[*] Extracting artifacts...
[*] Building timeline...
[*] Recovering suspicious files...
[*] Generating forensic report...
[+] Investigation complete
[+] Report saved to: reports/forensic_report_2025-01-16_14-32-01.md
Recovered files will appear in recovered_files/
Reports will appear in reports/

Ethical Disclaimer
This project is strictly for educational and defensive cybersecurity purposes.
It does not execute, detonate, or distribute malware.
Do not use these techniques on systems or data you do not own or have explicit authorization to analyze.

Portfolio Value
This project demonstrates practical DFIR fundamentals and aligns with responsibilities commonly associated with:

SOC Analyst (Tier 2)

Incident Responder

Junior DFIR Analyst

Blue Team Operations

Author
Matthew Scott Keith Jr.