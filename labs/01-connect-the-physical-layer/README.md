# Project 1: Connect the Physical Layer

A Cisco Packet Tracer lab from Cisco Networking Academy.

**What I did:** I looked at real router and switch hardware, picked the right expansion modules, cabled a small network across two sites, and checked that everything connects. The activity scored 100%.

**Skills:** Cisco router and switch interfaces, expansion modules, copper straight-through / cross-over / fibre / serial DCE cables, `show ip interface brief`, `show interface`, wireless and cellular clients.

![The full network](images/01-topology.png)

## The network

2 routers (East and West), 4 switches (Switch1 to Switch4), 9 PCs (PC1 to PC9), 1 DHCP server, 1 access point, 1 laptop, and 1 tablet on a cell tower.

## Part 1: The hardware

On the East router:

- Management ports: Console, Auxiliary, and USB
- 8 physical interfaces in total
- GigabitEthernet0/0 default bandwidth: 1,000,000 Kbps
- Serial0/0/0 default bandwidth: 1544 Kbps (this number is only used for routing metrics, not real speed)
- 1 expansion slot on East, and 1 on Switch2

## Part 2: The modules

Two problems, two modules:

| Problem | Module | Note |
| --- | --- | --- |
| PC1 to PC3 need ports on East, and there is no room for a new switch | HWIC-4ESW | Adds 4 switched ports to the router |
| Switch2 needs a gigabit fibre link to Switch3 | PT-SWITCH-NM-1FGE | Shows up in the switch as Gi5/1 |

**Rule:** turn the device off before you put a module in. Modules are not hot-swappable.

## Part 3: The cabling

15 links in total:

| From | Port | Cable | To | Port |
| --- | --- | --- | --- | --- |
| East | Gi0/0 | Straight-through | Switch1 | Gi0/1 |
| East | Gi0/1 | Straight-through | Switch4 | Gi0/1 |
| East | Fa0/1/0 | Straight-through | PC1 | Fa0 |
| East | Fa0/1/1 | Straight-through | PC2 | Fa0 |
| East | Fa0/1/2 | Straight-through | PC3 | Fa0 |
| Switch1 | Fa0/1 | Straight-through | PC4 | Fa0 |
| Switch1 | Fa0/2 | Straight-through | PC5 | Fa0 |
| Switch1 | Fa0/3 | Straight-through | PC6 | Fa0 |
| Switch4 | Gi0/2 | Cross-over | Switch3 | Gi3/1 |
| Switch3 | Gi5/1 | Fibre | Switch2 | Gi5/1 |
| Switch2 | Fa0/1 | Straight-through | PC7 | Fa0 |
| Switch2 | Fa1/1 | Straight-through | PC8 | Fa0 |
| Switch2 | Fa2/1 | Straight-through | PC9 | Fa0 |
| Switch2 | Gi3/1 | Straight-through | Access Point | Port 0 |
| East | Se0/0/0 | Serial DCE | West | Se0/0/0 |

The serial link needs a **DCE** end. That end provides the clock, so the link can run.

## Part 4: Checking it works

`show ip interface brief` on East. Every link that should be up is up/up:

- Gi0/0 — 172.30.1.1, up/up
- Gi0/1 — 172.31.1.1, up/up
- Serial0/0/0 — 10.10.10.1, up/up (the link to West)
- The HWIC ports Fa0/1/0 to Fa0/1/2 are up/up

![show ip interface brief on East](images/03-show-ip-int-brief.png)

## Part 5: Watching a packet

In Simulation mode I followed a DNS request leaving the West router. The PDU details show how the packet is built, layer by layer:

- Layer 7: DNS
- Layer 4: UDP, source port 1025, destination port 53
- Layer 3: source IP 10.10.20.1, destination 255.255.255.255 (broadcast)
- Layer 2: Ethernet frame, destination MAC FFFF.FFFF.FFFF (broadcast)

Because the next hop is a broadcast, ARP sets the frame's destination MAC to the broadcast address.

![PDU details at West](images/06-pdu-west.png)

## What I learned

- Power the device off before installing a module.
- Pick the cable type by the two devices you are joining.
- A serial link only works if one end is DCE and provides clocking.
- Do not run Wi-Fi and cellular on the same device at the same time.

## Files

| File | What it is |
| --- | --- |
| `A4SSharma.pka` | The Packet Tracer activity file |
| `images/01-topology.png` | The full network |
| `images/03-show-ip-int-brief.png` | Interface check on East |
| `images/06-pdu-west.png` | A DNS packet at West, layer by layer |
