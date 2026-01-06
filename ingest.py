import os
import hashlib
from datetime import datetime

def calculate_hash(file_path):
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(8192):
            sha256.update(chunk)
    return sha256.hexdigest()

def ingest_evidence(evidence_path):
    evidence = []

    for root, _, files in os.walk(evidence_path):
        for file in files:
            full_path = os.path.join(root, file)

            stats = os.stat(full_path)

            record = {
                "path": full_path,
                "filename": file,
                "size": stats.st_size,
                "created": datetime.fromtimestamp(stats.st_ctime),
                "modified": datetime.fromtimestamp(stats.st_atime),
                "sha256": calculate_hash(full_path)
            }
            
            evidence.append(record)

    return evidence