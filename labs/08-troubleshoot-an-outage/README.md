# Project 8: Troubleshoot an Outage

A Cisco Packet Tracer lab. Lab 5 of the 6-lab office network series. Start from the finished Project 7 file and save a copy as `08-troubleshoot-an-outage.pkt`.

**Status:** Packet Tracer file built (`08-troubleshoot-an-outage.pkt` in this folder, devices cabled and configured). My test results and screenshots go in the last section after I open it and run the checks.

**Goal:** One PC has lost connectivity while everyone else is fine. Find the cause, fix it, and write it up like a closed support ticket.

**Skills:** Bottom-up troubleshooting (physical, data link, network), `show interfaces status`, `show ip interface brief`, `show running-config interface`, ping tests in order: gateway, server, name.

## The ticket

> Staff-PC2 user reports: "No network since this morning. The person beside me is fine."

One user affected and a neighbour working means the router, switch and DHCP are probably healthy. The fault is likely at this PC, its cable, or its switch port. Start there, not at the router.

## Part 1 - Introduce the fault

On S1, paste `configs/S1-fault.txt`. This shuts down Fa0/2, the Staff-PC2 port. If you are practising with a partner, have them run this step so you diagnose blind.

## Part 2 - Diagnose bottom-up

Work the layers in order. Write down each result before moving on.

**Layer 1 - Physical**
1. Look at the link light on Staff-PC2 and on S1 Fa0/2. Both dark or red means no link.
2. Check the cable is connected at both ends in the topology.

**Layer 2 - Data link / switch port**
3. On S1: `show interfaces status`. Find Fa0/2. Status `disabled` means the port is shut down. Status `notconnect` means the port is up but nothing is linked. Status `connected` with a VLAN means look higher.
4. On S1: `show running-config interface fastEthernet0/2`. A `shutdown` line confirms an admin shutdown, not a cable fault.

**Layer 3 - Network (only if the port is connected)**
5. `ipconfig` on Staff-PC2. Look for 169.254.x.x (no DHCP answer) or a wrong gateway.
6. Ping in order: gateway 192.168.10.1, then server 192.168.10.5, then `intranet.office.local`. The first failure tells you where the break is.

## Part 3 - Fix and verify

1. On S1, paste `configs/S1-fix.txt` to bring Fa0/2 back up.
2. Wait for the link light to go green. On Staff-PC2 run `ipconfig /renew` so it takes a fresh lease.
3. Verify all three: `ping 192.168.10.1`, `ping 192.168.10.5`, `ping intranet.office.local`.
4. On S1, `show interfaces status` shows Fa0/2 connected in VLAN 10.

## Part 4 - Close the ticket

Fill this in with your own words. This is the story you tell in an interview.

- **Reported:** One staff PC offline, neighbour fine.
- **Checked first:**
- **Found:**
- **Fix:**
- **Verified:**
- **Prevention:** (example - document switch port descriptions so a shutdown port is easy to spot, and check `show interfaces status` before touching PC settings)

## Try it again with a different fault

Once this one is easy, repeat the lab with one of these instead. Diagnose without looking at the list:

- Move Staff-PC2's cable to Fa0/3 (guest VLAN) - it gets a 192.168.20.x lease and loses staff access.
- Set a static IP on Staff-PC2 with the wrong gateway, 192.168.10.254.
- Give Staff-PC2 the same static IP as Staff-PC1 - duplicate address.
- Delete the STAFF DHCP pool on R1 - new leases fail, existing ones keep working until they expire.

## Screenshots to save

- `images/01-port-disabled.png` - `show interfaces status` with Fa0/2 disabled
- `images/02-pc-offline.png` - Staff-PC2 failing to ping the gateway
- `images/03-pc-restored.png` - all three pings working after the fix

## My results

- Date built:
- What I checked first:
- What I found:
- How I verified the fix:
- One thing I learned:

## Files

| File | What it is |
| --- | --- |
| `configs/S1-fault.txt` | Shuts down the Staff-PC2 port |
| `configs/S1-fix.txt` | Brings the port back up |
| `08-troubleshoot-an-outage.pkt` | The built Packet Tracer lab, ready to open and test |
