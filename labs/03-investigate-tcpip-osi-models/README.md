# Project 3: Investigate the TCP/IP and OSI Models in Action

A Cisco Packet Tracer lab from Cisco Networking Academy.

**What I did:** I used Simulation mode to watch a web page request travel between a PC and a web server, step by step. I opened each packet and read what happens at every layer of the OSI and TCP/IP models.

**Skills:** Packet Tracer Simulation mode, event list and filters, PDU details, OSI model, TCP/IP model, encapsulation, DNS, TCP, HTTP.

![The setup — one web server, one web client](images/01-topology.png)

## The setup

Only two devices:

- **Web Server** — serves the web page and answers DNS
- **Web Client** — a PC with a web browser

In the Physical view, the same setup sits in the Main Wiring Closet: the server is in the rack, the client PC is on the table, and one cable run joins them. Everything in this lab travels over that one link.

![The physical setup — server in the rack, client on the table](images/03-wiring-closet.png)

## Part 1: Examine HTTP web traffic

1. Switch Packet Tracer from Realtime to **Simulation** mode. Time stops, and every packet becomes an event I can step through.
2. On the Web Client, open the web browser and go to **www.osi.local**.
3. Press **Capture/Forward** to move the traffic one event at a time.
4. Click any event to open its **PDU Information** window:
   - **OSI Model tab** — what each layer adds, in plain steps
   - **Outbound / Inbound PDU Details tab** — the real fields inside the packet

What the first packet shows at the Web Client:

- **Layer 7 (Application):** the HTTP request is created
- **Layer 4 (Transport):** TCP adds the ports — destination port **80** (web)
- **Layer 3 (Network):** IP adds the source and destination addresses
- **Layer 2 (Data Link):** Ethernet adds the MAC addresses
- **Layer 1 (Physical):** the frame goes out onto the wire as bits

Going up the layers at the other end is the same thing in reverse. When the server replies, the arrow flips — the server is now the sender.

## Part 2: The whole TCP/IP suite at work

With all event types shown, one simple page request turns into a full conversation:

| Step | Protocol | Job |
| --- | --- | --- |
| 1 | **DNS** | Turns the name www.osi.local into an IP address (port 53) |
| 2 | **TCP** | Opens the connection, agrees the settings, and closes it at the end |
| 3 | **HTTP** | Asks for the page and delivers it (port 80) |
| 4 | **ARP** | Finds the MAC address for a destination IP on the local network |

My event list shows exactly this order — DNS first, then TCP, then HTTP — and the whole exchange finishes in about 0.010 seconds of network time.

![The event list — DNS, TCP, then HTTP](images/02-simulation-events.png)

## The big idea: encapsulation

Data gets wrapped at every layer, and each layer has its own name for the package (the PDU):

| Layer | PDU name |
| --- | --- |
| Application | Data |
| Transport | Segment |
| Network | Packet |
| Data Link | Frame |
| Physical | Bits |

The receiving side unwraps the package layer by layer, in the reverse order.

## What I learned

- A name is not an address — DNS has to run before the web request can even start.
- TCP does more than carry data: it opens, manages, and closes the session.
- The OSI tab gives the simple story; the PDU Details tab gives the real fields. Reading both together makes the layers click.
- Simulation mode is the best way to learn this — you can stop time and open every single packet.

## Files

| File | What it is |
| --- | --- |
| `A3SSharma.pka` | The Packet Tracer activity file |
| `images/01-topology.png` | The setup and the activity objectives |
| `images/02-simulation-events.png` | The event list from the simulation |
| `images/03-wiring-closet.png` | The physical setup in the Main Wiring Closet |
