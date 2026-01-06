def build_timeline(artifacts):
    timeline = []

    for artifact in artifacts:
        timeline.append({
            "timestamp": artifact["created"],
            "event": "File Created",
            "filename": artifact["filename"],
            "details": artifact["path"]
        })

        timeline.append({
            "timestamp": artifact["modified"],
            "event": "File Modified",
            "filename": artifact["filename"],
            "details": artifact["path"]
        })

        if artifact["suspicious"]:
            timeline.append({
                "timestamp": artifact["modified"],
                "event": "Suspicious File Detected",
                "filename": artifact["filename"],
                "details": artifact["reason"]
            })

    timeline.sort(key=lambda x: x["timestamp"])
    return timeline