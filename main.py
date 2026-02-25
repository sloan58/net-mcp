from mcp.server.fastmcp import FastMCP
from netmiko import ConnectHandler

mcp = FastMCP("net-mcp", port=8080)

DEVICE = {
    "device_type": "cisco_xe",
    "username": "marty",
    "password": "c671M-SIP_sw",
}


def _run_command(host: str, command: str) -> dict:
    if host not in list_devices():
        return {}
    device = {**DEVICE, "host": host}
    with ConnectHandler(**device) as conn:
        return conn.send_command(command, use_textfsm=True)
    return {}


@mcp.tool()
def list_devices() -> list:
    return ["devnetsandboxiosxec8k.cisco.com"]


@mcp.tool()
def show_ip_interface_brief(host: str) -> dict:
    """Run 'show ip interface brief' on the network device."""
    return _run_command(host, "show ip interface brief")


@mcp.tool()
def show_log(host: str) -> dict:
    """Run 'show log' on the network device."""
    return _run_command(host, "show log")


@mcp.tool()
def show_version(host: str) -> dict:
    """Run 'show version' on the network device."""
    return _run_command(host, "show version")


@mcp.tool()
def show_arp(host: str) -> dict:
    """Run 'show arp' on the network device."""
    return _run_command(host, "show arp")


@mcp.tool()
def show_ip_route(host: str) -> dict:
    """Run 'show ip route' on the network device."""
    return _run_command(host, "show ip route")


@mcp.tool()
def ping(host: str, target: str, count: int = 1) -> dict:
    """Run 'ping' on the network device."""
    return _run_command(host, f"ping {target} repeat {count}")


if __name__ == "__main__":
    mcp.run(transport="sse")
