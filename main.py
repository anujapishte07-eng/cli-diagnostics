import os
import sys
import json
import shutil
import platform

def run_diagnostics():

    report = {
        "Python Version": platform.python_version(),
        "Operating System": platform.system(),
        "Machine": platform.machine(),
        "Disk Space Available": shutil.disk_usage(
            os.getcwd()
        ).free // (1024 * 1024),
        "PATH Configured": bool(os.environ.get("PATH")),
        "Developer Tools": {
            "Git": shutil.which("git") is not None,
            "Python": shutil.which("python") is not None
        }
    }

    print("\n===== CLI DIAGNOSTICS REPORT =====")

    for key, value in report.items():
        print(f"{key}: {value}")

    print("\n===== JSON REPORT =====")
    print(json.dumps(report, indent=4))

    return 0 if report["PATH Configured"] else 1


if __name__ == "__main__":
    sys.exit(run_diagnostics())