import os

SUSPICIOUS_EXTENSIONS = [
    ".exe", ".dll", ".ps1", ".bat", ".js", ".vbs"
]

def extract_artifacts(evidence):
    artifacts = []

    for item in evidence:
        _, ext = os.path.splitext(item["filename"])
        suspicious = False
        reason = None

        if ext.lower() in SUSPICIOUS_EXTENSIONS:
            suspicious = True
            reason = f"Suspicious extension: {ext}"

        if ".pdf.exe" in item["filename"].lower():
            suspicious = True
            reason = "Double extension detected"

        artifact = {
            "filename": item["filename"],
            "path": item["path"],
            "extension": ext,
            "size": item["size"],
            "created": item["created"],
            "modified": item["modified"],
            "suspicious": suspicious,
            "reason": reason
        }

        artifacts.append(artifact)

    return artifacts