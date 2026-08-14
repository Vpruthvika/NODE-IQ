from collectors.base import run_command


def get_user_cron():
    return run_command([
        "crontab",
        "-l"
    ])


def get_system_cron():
    return run_command([
        "cat",
        "/etc/crontab"
    ])


def get_cron_directories():
    return run_command([
        "bash",
        "-c",
        "ls -l /etc/cron.*"
    ])


def get_systemd_timers():
    return run_command([
        "systemctl",
        "list-timers",
        "--all"
    ])
