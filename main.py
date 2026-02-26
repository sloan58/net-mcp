import os

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from netmiko import ConnectHandler
from pymongo import MongoClient

load_dotenv()

mcp = FastMCP("net-mcp", port=8080)

mongo_client = MongoClient(os.environ["MONGO_URL"])
db = mongo_client[os.environ["MONGO_DB"]]
collection = db[os.environ["MONGO_COLLECTION"]]


def _run_command(name: str, command: str) -> dict:
    device = collection.find_one({"name": name})
    if not device:
        return {}
    conn_params = {
        "device_type": device["device_type"],
        "host": device["host"],
        "username": device["username"],
        "password": device["password"],
    }
    with ConnectHandler(**conn_params) as conn:
        return conn.send_command(command, use_textfsm=True)


@mcp.tool()
def list_devices() -> list:
    """List all available network devices."""
    return [d["name"] for d in collection.find({}, {"name": 1, "_id": 0})]


@mcp.tool()
def show_ip_interface_brief(name: str) -> dict:
    """Run 'show ip interface brief' on the network device."""
    return _run_command(name, "show ip interface brief")


@mcp.tool()
def show_log(name: str) -> dict:
    """Run 'show log' on the network device."""
    return _run_command(name, "show log")


@mcp.tool()
def show_version(name: str) -> dict:
    """Run 'show version' on the network device."""
    return _run_command(name, "show version")


@mcp.tool()
def show_arp(name: str) -> dict:
    """Run 'show arp' on the network device."""
    return _run_command(name, "show arp")


@mcp.tool()
def show_ip_route(name: str) -> dict:
    """Run 'show ip route' on the network device."""
    return _run_command(name, "show ip route")


@mcp.tool()
def ping(name: str, target: str, count: int = 1) -> dict:
    """Run 'ping' on the network device."""
    return _run_command(name, f"ping {target} repeat {count}")


if __name__ == "__main__":
    mcp.run(transport="sse")
