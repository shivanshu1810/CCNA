# Project 5: Staff and Guest VLANs

A Cisco Packet Tracer lab. Lab 2 of the 6-lab office network series. Start from the finished Project 4 file and save a copy as `05-staff-and-guest-vlans.pkt`.

**Status:** Packet Tracer file built (`05-staff-and-guest-vlans.pkt` in this folder, devices cabled and configured). My test results and screenshots go in the last section after I open it and run the checks.

**Goal:** Separate staff and guests onto two VLANs, and prove a guest PC cannot reach a staff PC.

**Skills:** VLANs, access ports, trunk port, router-on-a-stick, subinterfaces, 802.1Q, extended ACL, `show vlan brief`, `show interfaces trunk`.

## The network

Add two guest PCs to the Project 4 network.

| Device | Connection | VLAN |
| --- | --- | --- |
| R1 G0/0 | to S1 G0/1 (trunk) | 10 and 20 |
| Staff-PC1 | S1 Fa0/1 | 10 STAFF |
| Staff-PC2 | S1 Fa0/2 | 10 STAFF |
| Guest-PC1 | S1 Fa0/3 | 20 GUEST |
| Guest-PC2 | S1 Fa0/4 | 20 GUEST |

## Addressing table

| Device | IP address | Mask | Default gateway |
| --- | --- | --- | --- |
| R1 G0/0.10 (staff gateway) | 192.168.10.1 | /24 | - |
| R1 G0/0.20 (guest gateway) | 192.168.20.1 | /24 | - |
| S1 VLAN 10 (management) | 192.168.10.2 | /24 | 192.168.10.1 |
| Staff-PC1 | 192.168.10.11 | /24 | 192.168.10.1 |
| Staff-PC2 | 192.168.10.12 | /24 | 192.168.10.1 |
| Guest-PC1 | 192.168.20.11 | /24 | 192.168.20.1 |
| Guest-PC2 | 192.168.20.12 | /24 | 192.168.20.1 |

## Build steps

1. Add Guest-PC1 and Guest-PC2. Cable them to S1 Fa0/3 and Fa0/4.
2. On S1, paste `configs/S1.txt`. This creates VLAN 10 and 20, sets the access ports, makes G0/1 a trunk, and moves switch management to VLAN 10.
3. On R1, paste `configs/R1.txt`. This removes the IP from G0/0, creates the two subinterfaces, and adds an ACL on the guest subinterface that blocks guest traffic to the staff network.
4. Set the PC addresses from the table.
5. Save the file.

Note: after step 2, S1 management is on VLAN 10, so the old VLAN 1 address from Project 4 is gone. That is expected.

## Checking it works

| Test | From | Command | Expected result |
| --- | --- | --- | --- |
| 1 | Staff-PC1 | `ping 192.168.10.12` | Replies - staff to staff works |
| 2 | Guest-PC1 | `ping 192.168.20.12` | Replies - guest to guest works |
| 3 | Guest-PC1 | `ping 192.168.20.1` | Replies - guest reaches its gateway |
| 4 | Guest-PC1 | `ping 192.168.10.11` | **Fails** - guests cannot reach staff |
| 5 | S1 | `show vlan brief` | Fa0/1-2 in VLAN 10, Fa0/3-4 in VLAN 20 |
| 6 | S1 | `show interfaces trunk` | G0/1 trunking, VLANs 10 and 20 allowed |
| 7 | R1 | `show access-lists` | ACL 110 shows matches after test 4 |

Test 4 failing is the point of this lab. If it replies, check the ACL is applied inbound on G0/0.20 and that Guest-PC1 is really in VLAN 20.

## Screenshots to save

- `images/01-topology.png` - staff and guest PCs on one switch
- `images/02-show-vlan-brief.png` - VLAN membership
- `images/03-guest-blocked.png` - guest ping to staff failing, guest ping to gateway working

## My results

- Date built:
- What I checked first:
- What I found:
- How I verified the fix:
- One thing I learned:

## Files

| File | What it is |
| --- | --- |
| `configs/R1.txt` | Subinterfaces and guest ACL |
| `configs/S1.txt` | VLANs, access ports and trunk |
| `05-staff-and-guest-vlans.pkt` | The built Packet Tracer lab, ready to open and test |
