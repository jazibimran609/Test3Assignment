# Test3Assignment

# Project Description

This script uses Python and Netmiko to connect to a VyOS router and configure interface descriptions, DHCP, DNS and NAT. It also saves the final router configuration to a text file called config_backup.txt.

# Modules Used

- argparse: Used to accept command-line arguments.
- getpass: Used to hide the password while it is being entered.
- netmiko: Used to establish an SSH connection and configure the VyOS router.

Netmiko must be installed before running the script:

    pip install netmiko

# How to Use

The username and IP address are required arguments.

    python Test3Assignment.py -username vyos -IpAddress 192.168.56.101 -interface -dhcp -dns -nat

Optional arguments:

- -interface: Configure interface descriptions.
- -dhcp: Configure the DHCP server.
- -dns: Configure DNS forwarding.
- -nat: Enable NAT rule 100.
- -h: Display the help menu.

The user can select any combination of these arguments and will be prompted to enter the required configuration details.

DHCP and DNS replace their previous configurations. NAT uses eth0 and the 192.168.0.0/24 network. NAT rule 100 is disabled if -nat is not supplied.

The script saves the final configuration to config_backup.txt and handles file-writing errors using a try-except block.

# Reflection

This assignment was really helpful in actually putting our learned skills to test. I chose the netmiko option as we are network engineers and I know, a lot of times we will encounter situations where we will have to automate network device configurations. Using Netmiko was not the difficult part but using the modules like argparse to create a command line interface was very challenging and I had to spend a fair amount of time trying to figure it out and getting it right. 

I used ChatGPT to help me understand Python syntax, particularly the argparse module, troubleshoot errors, review my code, and receive suggestions for improving my implementation. I developed and tested the script myself throughout the assignment, with ChatGPT providing guidance and examples when I encountered difficulties.

I also used GitHub as a version control tool throughout the development of this project. I regularly committed and pushed my changes after completing and testing different features, rather than uploading the entire project at the end.

