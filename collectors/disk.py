from collectors.base import run_command


def get_disk():
    return run_command(["df", "-h", "/"])


def get_inodes():
    return run_command(["df", "-i", "/"])
