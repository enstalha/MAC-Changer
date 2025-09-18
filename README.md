# MAC Address Changer

This Python script allows you to change the MAC address of a specified network interface on Linux.  
It can assign a random MAC address or use a user-specified MAC address.

---

## Features

- 🔄 Generate a random MAC address  
- 🎯 Assign a specific MAC address  
- ✅ Validate MAC address format  
- 🛡️ Root/sudo privileges check  

---

## Usage

### Assign a specific MAC address

```bash
sudo python3 my_mac_changer.py -i eth0 -m 00:11:22:33:44:55
```

### Assign a random MAC address

```bash
sudo python3 my_mac_changer.py -i wlan0
```

### Show help menu

```bash
python3 my_mac_changer.py --help
```

---

## Parameters

| Parameter | Description | Example |
|-----------|-------------|---------|
| -i, --interface | Network interface to change MAC address | eth0, wlan0 |
| -m, --mac       | New MAC address to assign | 00:11:22:33:44:55 |

---

## Example Output

```text
========== MAC ADDRESS CHANGER ==========

Current MAC: 08:00:27:8a:4c:5b
----------------------------------------
Random MAC address assigned: a2:b4:c6:d8:e0:f2
----------------------------------------
New MAC: a2:b4:c6:d8:e0:f2
----------------------------
Operation Is Success!

========================================
```

---

## Requirements

- 🐧 Linux OS  
- 🐍 Python 
- ⚡ Root/sudo privileges  

---

## Notes

- ❗ Root privileges are required to run the script  
- 📝 MAC address format: xx:xx:xx:xx:xx:xx (hexadecimal)  
- ⚠️ MAC address changes are temporary and reset on reboot  

---

## Supported Interfaces

- Ethernet interfaces (eth0, enp0s3, etc.)  
- Wireless interfaces (wlan0, wlp2s0, etc.)  
- Other network interfaces

---

**Important:** Changing your MAC address may be restricted on some networks. Use responsibly according to local laws and network policies.
