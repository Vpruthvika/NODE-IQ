from collectors.base import run_command


def get_passwd_permissions():
    return run_command([
        "ls",
        "-l",
        "/etc/passwd"
    ])


def get_shadow_permissions():
    return run_command([
        "ls",
        "-l",
        "/etc/shadow"
    ])


def get_home_permissions():
    return run_command([
        "ls",
        "-ld",
        "/home"
    ])


def get_passwd_stats():
    return run_command([
        "stat",
        "/etc/passwd"
    ])
