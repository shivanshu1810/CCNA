# Project 1: Connect the Physical Layer (Cisco Packet Tracer)

A Cisco Networking Academy lab where I identified router and switch hardware, installed the right expansion modules, cabled a small multi-site network, and verified connectivity.

**Skills shown:** Cisco router/switch interfaces, module selection, copper straight-through / cross-over / fibre / serial DCE cabling, `show ip interface brief`, `show interface`, wireless and cellular client setup.

## Files

| File | Description |
| --- | --- |
| `A4SSharma.pka` | Packet Tracer activity file |
| `images/` | Screenshots of my work |

![Full topology](images/01-topology.png)

## Devices

East (router), West (router), Switch1 to Switch4, PC1 to PC9, an access point, a laptop and a tablet.

## Part 1: East router and Switch2 hardware

| Question | Answer |
| --- | --- |
| Management ports | Console, Auxiliary, USB |
| Physical interfaces | 8 |
| Default bandwidth, Gi0/0 | 1,000,000 Kbps |
| Default bandwidth, Serial0/0/0 | 1544 Kbps (used for routing metrics, not real speed) |
| Expansion slots | 1 on East, 1 on Switch2 |

## Part 2: Modules

| Need | Module | Notes |
| --- | --- | --- |
| Connect PC1-PC3 to East without a new switch | HWIC-4ESW | 4 switched ports |
| Gigabit fibre link Switch2 to Switch3 | PT-SWITCH-NM-1FGE | Appeared as Gi5/1 |

The router has to be powered off before a module is inserted.

![Modules installed](images/02-modules.png)

## Part 3: Cabling (15 links)

| Device | Interface | Cable | Device | Interface |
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
| Switch2 | Gi3/1 | Straight-through | AccessPoint | Port 0 |
| East | Se0/0/0 | Serial DCE | West | Se0/0/0 |

## Part 4: Verification

![show ip interface brief on East](images/03-show-ip-int-brief.png)
![Laptop web test](images/04-laptop-web.png)
![Tablet over cellular](images/05-tablet-cellular.png)

## What I learned

- Modules are not hot-swappable; power the device off first.
- Match the cable type to the devices at each end.
- A serial link needs a DCE end to provide clocking.
- Don't run Wi-Fi and cellular together on one device.
