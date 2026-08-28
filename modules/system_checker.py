import subprocess
import os
import platform


def check_system_updates():
    os_name = platform.system()

    if os_name == "Linux":
        return {
            "updates": _check_updates(),
            "firewall": _check_firewall(),
            "encryption": _check_encryption(),
            "admin_accounts": _check_admin_accounts(),
        }
    elif os_name == "Windows":
        return {"updates": _check_updates_windows()}
    else:
        return {
            "updates": {"pending_updates": 0, "status": "Unsupported OS", "packages": []},
        }


def _check_updates():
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


def _check_firewall():
    try:
        result = subprocess.run(
            ["iptables", "-L", "INPUT"],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            return {
                "status": "Unknown",
                "message": "Could not verify firewall status without elevated privileges. Run manually with: sudo iptables -L INPUT",
            }

        lines = result.stdout.strip().split("\n")
        rules = [l for l in lines[2:] if l.strip()]

        if len(rules) == 0:
            return {"status": "Action Required", "message": "No INPUT rules found — firewall is not filtering incoming traffic."}
        else:
            return {"status": "Secure", "message": f"{len(rules)} INPUT rule(s) active."}
    except Exception as e:
        return {"status": "Error", "error": str(e)}

def _check_encryption():
    try:
        result = subprocess.run(
            ["lsblk", "-f"],
            capture_output=True,
            text=True,
            check=True,
        )
        if "crypto_LUKS" in result.stdout:
            return {"status": "Secure", "message": "LUKS encryption detected on at least one partition."}
        else:
            return {"status": "Action Required", "message": "No LUKS encryption detected. Disk is unencrypted."}
    except Exception as e:
        return {"status": "Error", "error": str(e)}


def _check_admin_accounts():
    try:
        result = subprocess.run(
            ["getent", "group", "sudo"],
            capture_output=True,
            text=True,
            check=True,
        )
        parts = result.stdout.strip().split(":")
        members = parts[3].split(",") if len(parts) > 3 and parts[3] else []

        return {
            "status": "Secure" if len(members) <= 1 else "Review Recommended",
            "admin_count": len(members),
            "admins": members,
        }
    except Exception as e:
        return {"status": "Error", "error": str(e)}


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