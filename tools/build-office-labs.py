"""Build the Project 4-9 office network .pkt files.

Uses the packet-tracer-pkt-format library to write Cisco Packet Tracer
files directly, with devices cabled and IOS configs already applied.
Packet Tracer is only needed to open and test the result.

Install and run from the repository root:
    pip install packet-tracer-pkt-format
    python tools/build-office-labs.py

Each lab is the working state for that stage. The fault in Projects
6, 7 and 8 is introduced by hand following the lab README, so the
diagnosis steps stay a real exercise. In Project 7 the two DNS A
records are also added by hand in Services > DNS on Server1.
"""

from pathlib import Path

from pkt_core import Lab

ROOT = Path(__file__).resolve().parent.parent
MASK = "255.255.255.0"

R1_BASE = [
    "hostname R1",
    "enable secret class",
    "service password-encryption",
    "banner motd #Authorized access only#",
]

S1_BASE = [
    "hostname S1",
    "enable secret class",
    "service password-encryption",
    "banner motd #Authorized access only#",
]

LINE_BLOCK = [
    "line con 0",
    " password cisco",
    " login",
    "line vty 0 4",
    " password cisco",
    " login",
]


def r1_lab4():
    return R1_BASE + [
        "interface GigabitEthernet0/0",
        " description Link to S1 - office LAN",
        " ip address 192.168.10.1 255.255.255.0",
        " no shutdown",
    ] + LINE_BLOCK


def s1_lab4():
    return S1_BASE + [
        "interface Vlan1",
        " ip address 192.168.10.2 255.255.255.0",
        " no shutdown",
        "ip default-gateway 192.168.10.1",
    ] + LINE_BLOCK


def r1_vlans(extra=None):
    cfg = R1_BASE + [
        "interface GigabitEthernet0/0",
        " no ip address",
        " no shutdown",
        "interface GigabitEthernet0/0.10",
        " description Staff VLAN 10 gateway",
        " encapsulation dot1Q 10",
        " ip address 192.168.10.1 255.255.255.0",
        "interface GigabitEthernet0/0.20",
        " description Guest VLAN 20 gateway",
        " encapsulation dot1Q 20",
        " ip address 192.168.20.1 255.255.255.0",
        "access-list 110 deny ip 192.168.20.0 0.0.0.255 192.168.10.0 0.0.0.255",
        "access-list 110 permit ip any any",
        "interface GigabitEthernet0/0.20",
        " ip access-group 110 in",
    ]
    return cfg + (extra or []) + LINE_BLOCK


DHCP = [
    "service dhcp",
    "ip dhcp excluded-address 192.168.10.1 192.168.10.10",
    "ip dhcp excluded-address 192.168.20.1 192.168.20.10",
    "ip dhcp pool STAFF",
    " network 192.168.10.0 255.255.255.0",
    " default-router 192.168.10.1",
    " dns-server 192.168.10.5",
    "ip dhcp pool GUEST",
    " network 192.168.20.0 255.255.255.0",
    " default-router 192.168.20.1",
    " dns-server 192.168.10.5",
]

LOGGING_R1 = [
    "service timestamps log datetime msec",
    "logging host 192.168.10.5",
    "logging trap informational",
    "snmp-server community public RO",
    "snmp-server location Office lab",
    "snmp-server contact IT Support",
]


def s1_vlans(server_port=False, logging=False):
    cfg = S1_BASE + [
        "vlan 10",
        " name STAFF",
        "vlan 20",
        " name GUEST",
        "interface FastEthernet0/1",
        " switchport mode access",
        " switchport access vlan 10",
        "interface FastEthernet0/2",
        " description Staff-PC2",
        " switchport mode access",
        " switchport access vlan 10",
        "interface FastEthernet0/3",
        " switchport mode access",
        " switchport access vlan 20",
        "interface FastEthernet0/4",
        " switchport mode access",
        " switchport access vlan 20",
    ]
    if server_port:
        cfg += [
            "interface FastEthernet0/5",
            " description Server1 - DNS and intranet",
            " switchport mode access",
            " switchport access vlan 10",
        ]
    cfg += [
        "interface GigabitEthernet0/1",
        " switchport mode trunk",
        " switchport trunk allowed vlan 10,20",
        "interface Vlan1",
        " no ip address",
        " shutdown",
        "interface Vlan10",
        " ip address 192.168.10.2 255.255.255.0",
        " no shutdown",
        "ip default-gateway 192.168.10.1",
    ]
    if logging:
        cfg += [
            "service timestamps log datetime msec",
            "logging host 192.168.10.5",
            "logging trap informational",
        ]
    return cfg + LINE_BLOCK


def set_dhcp_client(lab, device_name):
    """Switch an end device from static addressing to DHCP."""
    for device in lab.devs.findall("DEVICE"):
        if device.findtext("ENGINE/NAME") != device_name:
            continue
        for port in device.iter("PORT"):
            for tag, value in (("IP", "0.0.0.0"), ("SUBNET", "0.0.0.0"),
                               ("PORT_GATEWAY", "0.0.0.0"),
                               ("PORT_DHCP_ENABLE", "true")):
                element = port.find(tag)
                if element is not None:
                    element.text = value
        gateway = device.find("ENGINE/GATEWAY")
        if gateway is not None:
            gateway.text = "0.0.0.0"


def build(stage):
    """stage 4-9. Returns a Lab for that project."""
    lab = Lab()
    lab.prune_seed_devices()

    r1_cfg = r1_lab4() if stage == 4 else r1_vlans(
        DHCP if stage >= 6 else None)
    if stage == 9:
        r1_cfg = r1_vlans(DHCP + LOGGING_R1)
    s1_cfg = s1_lab4() if stage == 4 else s1_vlans(
        server_port=stage >= 7, logging=stage == 9)

    r1 = lab.add_device("2911", "R1", 420, 140, ios_config=r1_cfg)
    s1 = lab.add_device("2960-24TT", "S1", 420, 330, ios_config=s1_cfg)
    lab.link(r1, "GigabitEthernet0/0", s1, "GigabitEthernet0/1")

    pcs = [("Staff-PC1", "192.168.10.11", "192.168.10.1", "FastEthernet0/1", 180),
           ("Staff-PC2", "192.168.10.12", "192.168.10.1", "FastEthernet0/2", 360)]
    if stage >= 5:
        pcs += [("Guest-PC1", "192.168.20.11", "192.168.20.1", "FastEthernet0/3", 540),
                ("Guest-PC2", "192.168.20.12", "192.168.20.1", "FastEthernet0/4", 720)]

    for name, ip, gateway, switch_port, x in pcs:
        pc = lab.add_device("PC-PT", name, x, 560, pc_ip=(ip, MASK, gateway))
        lab.link(s1, switch_port, pc, "FastEthernet0")
        if stage >= 6:
            set_dhcp_client(lab, name)

    if stage >= 7:
        server = lab.add_device(
            "Server-PT", "Server1", 700, 330,
            pc_ip=("192.168.10.5", MASK, "192.168.10.1"))
        lab.link(s1, "FastEthernet0/5", server, "FastEthernet0")

    return lab


LABS = {
    4: "labs/04-small-office-network/04-small-office-network.pkt",
    5: "labs/05-staff-and-guest-vlans/05-staff-and-guest-vlans.pkt",
    6: "labs/06-fix-dhcp/06-fix-dhcp.pkt",
    7: "labs/07-fix-dns/07-fix-dns.pkt",
    8: "labs/08-troubleshoot-an-outage/08-troubleshoot-an-outage.pkt",
    9: "labs/09-monitoring-and-alerts/09-monitoring-and-alerts.pkt",
}

if __name__ == "__main__":
    for stage, relative in LABS.items():
        out = ROOT / relative
        build(stage).save(str(out))
        print(f"Project {stage}: {relative} ({out.stat().st_size} bytes)")
