# Project 7: Fix DNS

A Cisco Packet Tracer lab. Lab 4 of the 6-lab office network series. Start from the finished Project 6 file and save a copy as `07-fix-dns.pkt`.

**Status:** Packet Tracer file built (`07-fix-dns.pkt` in this folder, devices cabled and configured). My test results and screenshots go in the last section after I open it and run the checks.

**Goal:** Users can reach the office server by IP but not by name. Restore the internal DNS record and test the service by name.

**Skills:** DNS A records, Packet Tracer server services, DHCP dns-server option, `nslookup`, ping by hostname vs ping by IP.

## The network

Add one server to the staff VLAN.

| Device | Connection | IP address |
| --- | --- | --- |
| Server1 (Server-PT) | S1 Fa0/5, VLAN 10 | 192.168.10.5 static, gateway 192.168.10.1 |

Fa0/5 is not in VLAN 10 yet, so on S1 paste `configs/S1-server-port.txt` first. Set Server1 to static addressing: Desktop > IP Configuration, 192.168.10.5, mask 255.255.255.0, gateway 192.168.10.1. A server never takes a DHCP lease, and .5 is inside the excluded range from Project 6, so no PC will be handed this address.

## Part 1 - Set up working DNS

On Server1, open Services > DNS:

1. Turn the DNS service On.
2. Add record: name `intranet.office.local`, type A, address 192.168.10.5. Click Add.
3. Add record: name `files.office.local`, type A, address 192.168.10.5. Click Add.
4. Also turn on HTTP under Services, so the intranet page answers in a browser.

DHCP already hands out 192.168.10.5 as the DNS server (Project 6), so renew Staff-PC1 (`ipconfig /release`, `ipconfig /renew`) and confirm `ipconfig` shows DNS server 192.168.10.5.

Verify from Staff-PC1:

| Test | Command | Expected result |
| --- | --- | --- |
| 1 | `ping 192.168.10.5` | Replies - server reachable by IP |
| 2 | `nslookup intranet.office.local` | Returns 192.168.10.5 |
| 3 | `ping intranet.office.local` | Replies - name resolves and answers |
| 4 | Browser: `http://intranet.office.local` | Server web page loads |

## Part 2 - Break it

On Server1, Services > DNS: edit the `intranet.office.local` record so it points to 192.168.10.99, a dead address. Save it. This is the classic real-world fault: the server moved, the record did not.

From Staff-PC1, `ping intranet.office.local` now resolves but times out, while `ping 192.168.10.5` still works. That split result is the key clue: the network is fine, the name is wrong.

## Part 3 - Diagnose like a support ticket

1. Ping by IP first. If that works, stop checking cables and VLANs - it is not a connectivity fault.
2. `nslookup intranet.office.local`. Compare the answer with the server's real address.
3. `ipconfig` on the PC. Confirm the DNS server is 192.168.10.5. A wrong DNS server gives "could not find host" instead of a wrong address.
4. Check the record on Server1 under Services > DNS.

## Part 4 - Fix and verify

1. Correct the record back to 192.168.10.5.
2. From Staff-PC1: `nslookup intranet.office.local` returns 192.168.10.5.
3. `ping intranet.office.local` replies.
4. Open `http://intranet.office.local` in the PC browser and confirm the page loads.

Note: guest PCs cannot use this DNS server. The Project 5 ACL blocks guest traffic to the staff network, and the DNS server sits in it. In a real office, guests would get a public DNS server such as 8.8.8.8 from DHCP instead.

## Screenshots to save

- `images/01-dns-records.png` - the two A records on Server1
- `images/02-name-broken.png` - ping by name failing, ping by IP working
- `images/03-name-fixed.png` - nslookup and ping by name working

## My results

- Date built:
- What I checked first:
- What I found:
- How I verified the fix:
- One thing I learned:

## Files

| File | What it is |
| --- | --- |
| `configs/S1-server-port.txt` | Puts Fa0/5 in the staff VLAN |
| `07-fix-dns.pkt` | The built Packet Tracer lab, ready to open and test |
