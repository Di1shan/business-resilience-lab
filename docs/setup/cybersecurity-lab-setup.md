# Cybersecurity Lab Setup

## Host and Network

- **Host:** Mac
- **Virtualization:** VMware Fusion
- **Network:** Isolated VMware network with no public Internet access. The two VMs can communicate with each other.
- IP addresses below were used during lab testing; check the current VM addresses if connectivity fails.

## Kali Linux VM

- **Role:** Attacker/server and analysis machine
- **Tools:** Python and Wireshark
- **Lab IP:** `172.16.204.130`
- **Username:** Not specified

## Windows VM

- **System:** Windows 11 ARM64
- **Role:** Client/test victim machine
- **Tools:** Python
- **Username:** `cyberlab`
- **Lab IP:** `172.16.204.131`

## Login Password

- **Shared Windows/Kali login password:** `Admin`

## VM-to-VM Connectivity Tests

From Windows PowerShell or Command Prompt, ping Kali:

```powershell
ping 172.16.204.130
```

From the Kali terminal, ping Windows:

```bash
ping -c 4 172.16.204.131
```

Replies indicate that the destination VM responds over the lab network. If a test times out, check that both VMs are running, connected to the same isolated network, and using the listed IP addresses. A firewall may also block ping replies.
