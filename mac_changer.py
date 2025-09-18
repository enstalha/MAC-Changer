"""
MAC Address Changer
--------------------------------------------

This Python script allows you to change the MAC address of a specified network interface on Linux.
It can assign a random MAC address or use a user-specified MAC address in the format xx:xx:xx:xx:xx:xx.

Usage:
    # Assign a specific MAC address
    sudo python3 my_mac_changer.py -i eth0 -m 00:11:22:33:44:55

    # Assign a random MAC address
    sudo python3 my_mac_changer.py -i wlan0

Requirements:
    - Linux
    - Python
    - Root/sudo privileges
"""

import subprocess
import optparse
import re
import random
import os


def get_user_input():
    parse_object = optparse.OptionParser()
    parse_object.add_option("-i", "--interface", dest="interface", help="Interface to change MAC address")
    parse_object.add_option("-m", "--mac", dest="mac_address", help="New MAC address (format: xx:xx:xx:xx:xx:xx)")

    return parse_object.parse_args()

def change_mac_address(user_interface, user_mac_address):
    subprocess.call(["ifconfig", user_interface, "down"])
    subprocess.call(["ifconfig", user_interface, "hw", "ether", user_mac_address])
    subprocess.call(["ifconfig", user_interface, "up"])

def random_mac():
    mac = []

    for i in range(6):
        byte = random.randint(0, 255)
        mac.append(f"{byte:02x}")
    return ":".join(mac)

def check_new_mac(interface):
    ifconfig = subprocess.check_output(["ifconfig", interface])
    new_mac = re.search(r"\w\w:\w\w:\w\w:\w\w:\w\w:\w\w", str(ifconfig))

    if new_mac:
        return new_mac.group(0)
    else:
        return None

def check_is_root():
    if os.geteuid() != 0:
        print("You must run this script as root (use sudo).")
        exit()

def validate_mac(mac_address):
    pattern = r"^([0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2}$"

    match = re.match(pattern, mac_address)
    
    if match:
        return True
    else:
        return False

print("\n========== MAC ADDRESS CHANGER ==========\n")
(user_input, arguments) = get_user_input()

check_is_root()

current_mac = check_new_mac(user_input.interface)
print(f"Current MAC: {current_mac}")
print("----------------------------------------")

if not user_input.mac_address:
    user_input.mac_address = random_mac()
    print(f"Random MAC address assigned: {user_input.mac_address}")
else:
    if not validate_mac(user_input.mac_address):
        print("Invalid MAC format! Example: xx:xx:xx:xx:xx:xx")
        exit()
print("----------------------------------------")

change_mac_address(user_input.interface, user_input.mac_address)
finalized_mac = check_new_mac(str(user_input.interface))

print(f"New MAC: {finalized_mac}")
print("----------------------------")

if finalized_mac == user_input.mac_address:
    print("Operation Is Success!")
else:
    print("Operation Is Failed!")

print("\n========================================\n")
