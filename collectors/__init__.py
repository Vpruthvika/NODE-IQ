from collectors.memory_cpu import (
    get_memory,
    get_cpu,
    get_top_cpu_processes,
    get_io_stats,
)
from collectors.disk import get_disk, get_inodes
from collectors.services import (
    get_running_services,
    get_failed_services,
    get_enabled_services,
)
from collectors.logs import (
    get_recent_logs,
    get_error_logs,
    get_warning_logs,
    get_kernel_logs,
)
from collectors.network import (
    get_ip_address,
    get_routes,
    get_dns,
    get_open_ports,
    get_open_ports_with_process,
    get_firewall,
)
from collectors.cron import (
    get_user_cron,
    get_system_cron,
    get_cron_directories,
    get_systemd_timers,
)
from collectors.permissions import (
    get_passwd_permissions,
    get_shadow_permissions,
    get_home_permissions,
    get_passwd_stats,
)

# One entry per collector function. The description is what the model reads
# to decide whether a question needs this command run.
TOOL_REGISTRY = {
    "get_memory": {
        "function": get_memory,
        "description": "Memory and swap usage via `free -h`.",
    },
    "get_cpu": {
        "function": get_cpu,
        "description": "CPU model, core count, and architecture via `lscpu`.",
    },
    "get_top_cpu_processes": {
        "function": get_top_cpu_processes,
        "description": "Processes sorted by CPU usage via `ps aux --sort=-%cpu`.",
    },
    "get_io_stats": {
        "function": get_io_stats,
        "description": "Disk I/O statistics via `iostat`.",
    },
    "get_disk": {
        "function": get_disk,
        "description": "Root filesystem disk space usage via `df -h /`.",
    },
    "get_inodes": {
        "function": get_inodes,
        "description": "Root filesystem inode usage via `df -i /`.",
    },
    "get_running_services": {
        "function": get_running_services,
        "description": "Currently running systemd services via `systemctl list-units --type=service --state=running`.",
    },
    "get_failed_services": {
        "function": get_failed_services,
        "description": "Failed systemd services via `systemctl --failed`.",
    },
    "get_enabled_services": {
        "function": get_enabled_services,
        "description": "Services enabled to start on boot via `systemctl list-unit-files --type=service --state=enabled`.",
    },
    "get_recent_logs": {
        "function": get_recent_logs,
        "description": "Most recent 50 system log lines via `journalctl -n 50`.",
    },
    "get_error_logs": {
        "function": get_error_logs,
        "description": "Recent error-level log entries via `journalctl -p err -n 50`.",
    },
    "get_warning_logs": {
        "function": get_warning_logs,
        "description": "Recent warning-level log entries via `journalctl -p warning -n 50`.",
    },
    "get_kernel_logs": {
        "function": get_kernel_logs,
        "description": "Recent kernel ring buffer messages via `dmesg | tail`.",
    },
    "get_ip_address": {
        "function": get_ip_address,
        "description": "Network interfaces and IP addresses via `ip addr`.",
    },
    "get_routes": {
        "function": get_routes,
        "description": "Routing table via `ip route`.",
    },
    "get_dns": {
        "function": get_dns,
        "description": "DNS resolver configuration via `cat /etc/resolv.conf`.",
    },
    "get_open_ports": {
        "function": get_open_ports,
        "description": "Listening TCP/UDP ports via `ss -tuln`.",
    },
    "get_open_ports_with_process": {
        "function": get_open_ports_with_process,
        "description": "Listening ports with the owning process via `sudo ss -tulpn`.",
    },
    "get_firewall": {
        "function": get_firewall,
        "description": "Firewall (ufw) enabled/disabled status and rules via `sudo ufw status`.",
    },
    "get_user_cron": {
        "function": get_user_cron,
        "description": "Current user's cron jobs via `crontab -l`.",
    },
    "get_system_cron": {
        "function": get_system_cron,
        "description": "System-wide cron jobs via `cat /etc/crontab`.",
    },
    "get_cron_directories": {
        "function": get_cron_directories,
        "description": "Contents of /etc/cron.* directories via `ls -l /etc/cron.*`.",
    },
    "get_systemd_timers": {
        "function": get_systemd_timers,
        "description": "Scheduled systemd timers via `systemctl list-timers --all`.",
    },
    "get_passwd_permissions": {
        "function": get_passwd_permissions,
        "description": "File permissions on /etc/passwd via `ls -l /etc/passwd`.",
    },
    "get_shadow_permissions": {
        "function": get_shadow_permissions,
        "description": "File permissions on /etc/shadow via `ls -l /etc/shadow`.",
    },
    "get_home_permissions": {
        "function": get_home_permissions,
        "description": "Permissions on the /home directory via `ls -ld /home`.",
    },
    "get_passwd_stats": {
        "function": get_passwd_stats,
        "description": "Detailed file stats for /etc/passwd via `stat /etc/passwd`.",
    },
}
