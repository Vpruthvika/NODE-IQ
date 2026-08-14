from collectors.base import run_command


def get_running_services():
    return run_command([
        "systemctl",
        "list-units",
        "--type=service",
        "--state=running"
    ])


def get_failed_services():
    return run_command([
        "systemctl",
        "--failed"
    ])


def get_enabled_services():
    return run_command([
        "systemctl",
        "list-unit-files",
        "--type=service",
        "--state=enabled"
    ])
