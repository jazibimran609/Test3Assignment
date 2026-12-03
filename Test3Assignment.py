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

parser.add_argument('-interface',
action='store_true',
help="to set interface description")

parser.add_argument('-dhcp',
action='store_true',
help="to set dhcp server configuration")

parser.add_argument('-dns',
action='store_true',
help="to set dns server configuration")

parser.add_argument('-nat',
action='store_true',
help="to set nat configuration")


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
# config = connection.send_command("show interface")
# print(config)

# Set ethernet interface descriptions
if MyArgs.interface:
    print("Setting interface descriptions...")
    intconfig = []
    eth0 = input("Enter description for eth0: ")
    eth1 = input("Enter description for eth1: ")

    if eth0:
        intconfig.append(f'set interfaces ethernet eth0 description "{eth0}"')  
    if eth1:
        intconfig.append(f'set interfaces ethernet eth1 description "{eth1}"')
    if intconfig:
        connection.send_config_set(intconfig, exit_config_mode=False)
        connection.commit()
        connection.send_command("save")
        connection.exit_config_mode()
        config = connection.send_command("show interface")
        print(config)




connection.disconnect()