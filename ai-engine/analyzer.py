def analyze_issue(status):

    if status == "CrashLoopBackOff":
        return {
            "root_cause": "Application startup failure",
            "recommendation": "Check application logs"
        }

    elif status == "OOMKilled":
        return {
            "root_cause": "Memory exhausted",
            "recommendation": "Increase memory limits"
        }

    elif status == "ImagePullBackOff":
        return {
            "root_cause": "Image unavailable",
            "recommendation": "Verify image repository"
        }

    elif status == "HighCPU":
        return {
            "root_cause": "CPU bottleneck",
            "recommendation": "Scale deployment"
        }

    return {
        "root_cause": "Unknown",
        "recommendation": "Manual investigation required"
    }