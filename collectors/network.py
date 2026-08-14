from collectors.base import run_command


def get_ip_address():
    return run_command([
        "ip",
        "addr"
    ])


def get_routes():
    return run_command([
        "ip",
        "route"
    ])


def get_dns():
    return run_command([
        "cat",
        "/etc/resolv.conf"
    ])


def get_open_ports():
    return run_command([
        "ss",
        "-tuln"
    ])


def get_open_ports_with_process():
    return run_command([
        "sudo",
        "ss",
        "-tulpn"
    ])


def get_firewall():
    return run_command([
        "sudo",
        "ufw",
        "status"
    ])
