import subprocess
import os
import platform


def check_system_updates():
    os_name = platform.system()  

    if os_name == "Linux":
        return _check_updates_linux()
    elif os_name == "Windows":
        return _check_updates_windows()
    else:
        return {
            "pending_updates": 0,
            "status": "Unsupported OS",
            "packages": [],
        }


def _check_updates_linux():
    try:
        env = os.environ.copy()
        env["LANG"] = "C"

        result = subprocess.run(
            ["apt", "list", "--upgradable"],
            capture_output=True,
            text=True,
            check=True,
            env=env,
        )
        lines = result.stdout.strip().split("\n")
        upgradable = [
            line for line in lines if "Listing..." not in line and line.strip()
        ]
        count = len(upgradable)
        return {
            "pending_updates": count,
            "status": "Secure" if count == 0 else "Action Required",
            "packages": upgradable[:5],
        }
    except Exception as e:
        return {"pending_updates": 0, "status": "Error", "error": str(e)}

def _check_updates_windows():
    try:

        result = subprocess.run(
            ["powershell", "-Command",
             "Get-HotFix | Select-Object -Last 5 | Format-Table -HideTableHeaders"],
            capture_output=True,
            text=True,
            check=True,
        )
        lines = [l for l in result.stdout.strip().split("\n") if l.strip()]
        return {
            "pending_updates": len(lines),
            "status": "Info",
            "packages": lines[:5],
        }
    except Exception as e:
        return {"pending_updates": 0, "status": "Error", "error": str(e)}