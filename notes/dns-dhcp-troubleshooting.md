# DNS and DHCP — Study Notes

*December 5, 2026 — Network+ / CCNA study session*

## DHCP — how a device gets its address (DORA)

1. **Discover** — the client broadcasts "is there a DHCP server?" (it has no IP yet, so it uses 0.0.0.0 → 255.255.255.255).
2. **Offer** — a server offers an address from its pool (scope), along with a subnet mask, default gateway, and DNS server addresses.
3. **Request** — the client broadcasts a request for the offered address, so all servers know which offer was accepted.
4. **Acknowledge** — the server confirms the lease and records it.

Key facts:

- DHCP uses **UDP ports 67 (server) and 68 (client)**.
- A lease is time-limited. The client tries to renew at **50% of the lease (T1)** and rebinds at **87.5% (T2)**.
- If no server answers, a Windows client gives itself an **APIPA address (169.254.x.x)** — it can only talk to the local link, nothing else. Seeing 169.254 on `ipconfig` means DHCP failed.
- A **DHCP relay agent** (IP helper on a router or switch) forwards DHCP broadcasts across subnets, because broadcasts do not cross routers.

## DNS — how names become addresses

- **UDP port 53** for most queries; **TCP port 53** for zone transfers and oversized responses.
- Common record types:
  - **A** — name → IPv4 address
  - **AAAA** — name → IPv6 address
  - **CNAME** — alias pointing to another name
  - **MX** — mail server for the domain
  - **PTR** — reverse lookup (address → name)
  - **TXT** — text records, used for SPF/DKIM email checks
- Resolution order on a Windows client: local cache → hosts file → DNS server.
- A resolver asks **root → TLD → authoritative** servers (iterative), while the client asks its resolver once (recursive).

## Troubleshooting commands (Windows)

| Command | What it tells you |
| --- | --- |
| `ipconfig /all` | IP, mask, gateway, DHCP server, DNS servers, lease times |
| `ipconfig /release` then `ipconfig /renew` | Force a fresh DHCP lease |
| `ipconfig /flushdns` | Clear the local DNS cache |
| `nslookup <name>` | Test DNS resolution directly |
| `ping <gateway IP>` | Confirms local network reachability before blaming DNS |

## Service desk scenarios

- **"Internet is down" but the IP pings fine** → DNS problem. Test `nslookup` and try a known IP. Flush the cache, check the DNS server setting.
- **169.254 address** → DHCP problem. Check the cable/VLAN, renew the lease, then check whether the whole scope is out (many users) or one device.
- **Only one user cannot reach one site** → check the hosts file and the DNS cache before escalating.

*Next session: subnetting practice — borrowing bits and quick /24-splitting drills.*
