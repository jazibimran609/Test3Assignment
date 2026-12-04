def apply_config():
    connection.commit()
    connection.send_command("save")
    connection.exit_config_mode()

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
# print(MyArgs)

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
        apply_config()
        config = connection.send_command("show interface")
        print(config)

if MyArgs.dhcp:
    print("Setting DHCP server configuration...")
    network = input("Enter network address to configure DHCP server (e.g., 192.168.1.0/24): ")
    start = input("Enter start address for DHCP range (e.g., 192.168.1.100): ")
    stop = input("Enter stop address for DHCP range (e.g., 192.168.1.200): ")
    domain = input("Enter domain name for DHCP server (e.g., example.com): ")
    lease = input("Enter lease time in seconds (e.g., 86400): ")
    dnsrouter = input("Enter default router address for DHCP clients (e.g., 192.168.1.1): ")

    if network and start and stop and domain and lease and dnsrouter:
        dhcpconfig = [
            "delete service dhcp-server shared-network-name LAN",
            f'set service dhcp-server shared-network-name LAN subnet "{network}" default-router "{dnsrouter}"',
            f'set service dhcp-server shared-network-name LAN subnet "{network}" domain-name "{domain}"',
            f'set service dhcp-server shared-network-name LAN subnet "{network}" lease "{lease}"',
            f'set service dhcp-server shared-network-name LAN subnet "{network}" range 0 start "{start}"',
            f'set service dhcp-server shared-network-name LAN subnet "{network}" range 0 stop "{stop}"',
        ]
        connection.send_config_set(dhcpconfig, exit_config_mode=False)
        apply_config()
        config = connection.send_command("show config")
        print(config)




connection.disconnect()