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

parser.add_argument('-eth0',
type=str,
nargs='+',
help="Interface Description for Ethernet0")

parser.add_argument('-eth1',
type=str,
nargs='+',
help="Interface Description for Ethernet1")

MyArgs = parser.parse_args()

username = MyArgs.username
ip = MyArgs.IpAddress
ethernet0 = " ".join(MyArgs.eth0)
ethernet1 = " ".join(MyArgs.eth1)

vyos_router = {
"device_type": "vyos",
"host": ip,
"username": username,
"password": getpass.getpass("Enter password: "),
"port": 22,
}

connection = ConnectHandler(**vyos_router)
# config = connection.send_command("show interface")
# print(config)

IFconfig_commands = [
    f'set interfaces ethernet eth0 description "{ethernet0}"',
    f'set interfaces ethernet eth1 description "{ethernet1}"',
]

InterfaceConfig = connection.send_config_set(IFconfig_commands, exit_config_mode=False)

connection.commit()

config = connection.send_command("run show interface")
print(config)