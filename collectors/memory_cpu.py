from collectors.base import run_command


def get_memory():
    return run_command(["free", "-h"])


def get_cpu():
    return run_command(["lscpu"])


def get_top_cpu_processes():
    return run_command(
        ["bash", "-c", "ps aux --sort=-%cpu | head"]
    )


def get_io_stats():
    return run_command(["iostat"])
