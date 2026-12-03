import argparse
import getpass
from netmiko import ConnectHandler

parser=argparse.ArgumentParser(
description="Vyos Config Details",
)

parser.add_argument('-username',
type=str,
required=True,
help="a username to be listed")

parser.add_argument('-IpAddress',
type=str,
required=True,
help="an IP Address to be listed")

MyArgs = parser.parse_args()

username = MyArgs.username
ip = MyArgs.IpAddress

vyos_router = {
"device_type": "vyos",
"host": ip,
"username": username,
"password": getpass.getpass("Enter password: "),
"port": 22,
}

connection = ConnectHandler(**vyos_router)
config = connection.send_command("show interface")
print(config)
