# Project 6: Fix DHCP

A Cisco Packet Tracer lab. Lab 3 of the 6-lab office network series. Start from the finished Project 5 file and save a copy as `06-fix-dhcp.pkt`.

**Status:** Packet Tracer file built (`06-fix-dhcp.pkt` in this folder, devices cabled and configured). My test results and screenshots go in the last section after I open it and run the checks.

**Goal:** A PC cannot get an IP address. Find why, fix it, and verify the PC gets the right lease.

**Skills:** DHCP pools, excluded addresses, default-router and dns-server options, `show ip dhcp binding`, `show ip dhcp pool`, `ipconfig /release` and `/renew`, APIPA 169.254.x.x.

## Part 1 - Set up working DHCP

1. On R1, paste `configs/R1-dhcp-working.txt`. This creates a STAFF pool and a GUEST pool.
2. On all four PCs, open Desktop > IP Configuration and select DHCP.
3. Verify: each staff PC gets a 192.168.10.x address with gateway 192.168.10.1, each guest PC gets 192.168.20.x with gateway 192.168.20.1.
4. On R1, run `show ip dhcp binding` and screenshot the leases.

Reserved addresses: .1 to .10 in each network are excluded, so the router, switch and server addresses are never handed out.

## Part 2 - Break it

On R1, paste `configs/R1-dhcp-fault.txt`. This removes the STAFF pool's default-router and points its network at the wrong subnet. Do not look at the file again until you have diagnosed it.

Then on Staff-PC1: Desktop > Command Prompt, run `ipconfig /release` then `ipconfig /renew`.

## Part 3 - Diagnose like a support ticket

Check in this order and write down what you see at each step:

1. `ipconfig` on the PC. A 169.254.x.x address means the PC got no DHCP answer at all. A 192.168.10.x address with no gateway means the lease came through but an option is wrong.
2. Link lights and switch port: is the PC connected and in VLAN 10? (`show vlan brief` on S1)
3. `show ip dhcp binding` on R1. Is there a lease for this PC?
4. `show ip dhcp pool` on R1. Check the pool network, the leased count and the excluded range.
5. `show running-config | section dhcp` on R1. Read the pool line by line: network, default-router, dns-server.

## Part 4 - Fix and verify

1. On R1, paste `configs/R1-dhcp-working.txt` again to restore the correct pool.
2. On Staff-PC1, run `ipconfig /release` then `ipconfig /renew`.
3. Verify all three: correct 192.168.10.x address, gateway 192.168.10.1, and `ping 192.168.10.1` replies.
4. Run `show ip dhcp binding` on R1 and confirm the new lease is listed.
5. Repeat the renew on Staff-PC2, Guest-PC1 and Guest-PC2 so every PC holds a clean lease.

## Screenshots to save

- `images/01-dhcp-bindings.png` - leases on R1
- `images/02-pc-no-address.png` - the broken PC after renew
- `images/03-pc-fixed.png` - correct address and gateway after the fix

## My results

- Date built:
- What I checked first:
- What I found:
- How I verified the fix:
- One thing I learned:

## Files

| File | What it is |
| --- | --- |
| `configs/R1-dhcp-working.txt` | Correct STAFF and GUEST pools |
| `configs/R1-dhcp-fault.txt` | The fault to introduce in Part 2 |
| `06-fix-dhcp.pkt` | The built Packet Tracer lab, ready to open and test |
