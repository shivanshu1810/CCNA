# Project 2: Basic Switch and End Device Configuration

A Cisco Packet Tracer lab from Cisco Networking Academy.

**What I did:** I set up a small LAN with two switches and two PCs. I configured both switches from the command line (CLI), set their names and passwords, gave every device an IP address, saved the setup, and proved the two PCs can talk to each other. The activity scored 100%.

**Skills:** Cisco IOS CLI, console access, hostnames, line and secret passwords, password encryption, MOTD banner, VLAN 1 management IP, saving the startup config, PC IP settings, `ping` testing.

![The network and the addressing table](images/01-topology.png)

## The network

2 switches and 2 PCs, already cabled:

- **Room-145** (switch) — the Manager PC connects here
- **Room-146** (switch) — the Reception PC connects here
- The two switches connect to each other

## Addressing table

| Device | Interface | IP address | Subnet mask |
| --- | --- | --- | --- |
| Room-145 | VLAN 1 | 172.16.5.35 | 255.255.255.0 |
| Room-146 | VLAN 1 | 172.16.5.40 | 255.255.255.0 |
| Manager | NIC | 172.16.5.50 | 255.255.255.0 |
| Reception | NIC | 172.16.5.60 | 255.255.255.0 |

All four addresses sit in the same network (172.16.5.0/24), so every device can reach every other device.

## What I configured

On **each switch**, using a console connection and the CLI:

1. Set the hostname (Room-145 / Room-146).
2. Set the password for the console and vty lines (the password given in the activity).
3. Set the secret (enable) password given in the activity.
4. Turned on password encryption, so no password shows in clear text.
5. Set a message-of-the-day (MOTD) banner.
6. Gave VLAN 1 the IP address from the table and turned it on (`no shutdown`).
7. Saved the running config to the startup config, so the setup survives a reload.

On **each PC**: set the IP address and subnet mask from the table.

## The main commands

| Command | What it does |
| --- | --- |
| `hostname Room-145` | Names the switch |
| `enable secret <password>` | Protects privileged (enable) mode |
| `service password-encryption` | Encrypts all clear text passwords in the config |
| `banner motd #...#` | Sets the login banner |
| `interface vlan1` then `ip address 172.16.5.35 255.255.255.0` | Gives the switch its management IP |
| `no shutdown` | Turns the interface on |
| `copy running-config startup-config` | Saves the setup |

## Checking it works

From the Manager PC, I pinged Reception (172.16.5.60):

- 4 packets sent, 4 received, **0% loss**
- Round trip under 1 ms

That one test proves the whole chain works: both PC addresses, both switches, and the link between the switches.

![Ping from Manager to Reception — 0% loss](images/02-ping-test.png)

## What I learned

- A switch still needs its own IP (on VLAN 1) so you can manage it.
- `enable secret` is stronger than a plain password, and `service password-encryption` hides the rest.
- Always save with `copy running-config startup-config`. If you do not save, a reload wipes your work.
- One simple ping at the end checks the whole network at once.

## Files

| File | What it is |
| --- | --- |
| `A2SSharma.pka` | The Packet Tracer activity file |
| `images/01-topology.png` | The network and the addressing table |
| `images/02-ping-test.png` | The ping test, Manager to Reception |
