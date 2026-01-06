import os
import shutil

RECOVERY_DIR = "recovered_files"

def recover_files(artifacts):
    recovered = []

    os.makedirs(RECOVERY_DIR, exist_ok=True)

    for artifact in artifacts:
        if artifact["suspicious"]:
            safe_name = artifact["filename"].replace(".", "_")
            destination = os.path.join(RECOVERY_DIR, safe_name)

            shutil.copy2(artifact["path"], destination)

            recovered.append({
                "original_path": artifact["path"],
                "recovered_path": destination,
                "reason": artifact["reason"]
            })
        
    return recovered