from collectors.base import run_command


def get_recent_logs():
    return run_command([
        "journalctl",
        "-n",
        "50"
    ])


def get_error_logs():
    return run_command([
        "journalctl",
        "-p",
        "err",
        "-n",
        "50"
    ])


def get_warning_logs():
    return run_command([
        "journalctl",
        "-p",
        "warning",
        "-n",
        "50"
    ])


def get_kernel_logs():
    return run_command([
        "bash",
        "-c",
        "dmesg | tail"
    ])
