# Project 4: Small Office Network

A Cisco Packet Tracer lab. This is lab 1 of a 6-lab office network series (Projects 4 to 9). Each lab builds on the one before it.

**Status:** Packet Tracer file built (`04-small-office-network.pkt` in this folder, devices cabled and configured). My test results and screenshots go in the last section after I open it and run the checks.

**Goal:** Build a small office network with one router, one switch and two workstations, then prove every device can reach every other device.

**Skills:** Router and switch CLI, interface IP addressing, default gateway, switch management IP, `ping`, `show ip interface brief`, saving configs.

## The network

| Device | Packet Tracer model | Connection |
| --- | --- | --- |
| R1 | 2911 router | G0/0 to S1 G0/1 |
| S1 | 2960 switch | Fa0/1 to Staff-PC1, Fa0/2 to Staff-PC2 |
| Staff-PC1 | PC-PT | Fa0 to S1 Fa0/1 |
| Staff-PC2 | PC-PT | Fa0 to S1 Fa0/2 |

Use copper straight-through cables for PC to switch and switch to router.

## Addressing table

Network: 192.168.10.0/24

| Device | Interface | IP address | Subnet mask | Default gateway |
| --- | --- | --- | --- | --- |
| R1 | G0/0 | 192.168.10.1 | 255.255.255.0 | - |
| S1 | VLAN 1 | 192.168.10.2 | 255.255.255.0 | 192.168.10.1 |
| Staff-PC1 | NIC | 192.168.10.11 | 255.255.255.0 | 192.168.10.1 |
| Staff-PC2 | NIC | 192.168.10.12 | 255.255.255.0 | 192.168.10.1 |

## Build steps

1. Place R1, S1, Staff-PC1 and Staff-PC2. Cable them as in the table above.
2. On R1, paste `configs/R1.txt` into the CLI.
3. On S1, paste `configs/S1.txt` into the CLI.
4. On each PC, open Desktop > IP Configuration and enter the IP, mask and gateway from the table.
5. Save the Packet Tracer file as `04-small-office-network.pkt`.

## Checking it works

Run these in order. Do not move on until each one passes.

| Test | From | Command | Expected result |
| --- | --- | --- | --- |
| 1 | Staff-PC1 | `ping 192.168.10.12` | 4 replies, 0% loss |
| 2 | Staff-PC1 | `ping 192.168.10.2` | 4 replies, 0% loss |
| 3 | Staff-PC1 | `ping 192.168.10.1` | 4 replies, 0% loss |
| 4 | R1 | `show ip interface brief` | G0/0 up/up with 192.168.10.1 |
| 5 | S1 | `show ip interface brief` | VLAN 1 up/up with 192.168.10.2 |

If a ping fails, check in this order: cable and link lights, PC IP and gateway, switch port status (`show interfaces status`), router interface (`show ip interface brief`).

## Screenshots to save

- `images/01-topology.png` - the full network with green link lights
- `images/02-ping-tests.png` - the three pings from Staff-PC1
- `images/03-show-ip-interface-brief.png` - R1 interface output

## My results

- Date built:
- What I checked first:
- What I found:
- How I verified the fix:
- One thing I learned:

## Files

| File | What it is |
| --- | --- |
| `configs/R1.txt` | Router config to paste into the CLI |
| `configs/S1.txt` | Switch config to paste into the CLI |
| `04-small-office-network.pkt` | The built Packet Tracer lab, ready to open and test |
