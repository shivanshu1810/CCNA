# Project 9: Monitoring and Alerts

A Cisco Packet Tracer lab plus a small Python monitor. Lab 6 of the 6-lab office network series. Start from the finished Project 8 file and save a copy as `09-monitoring-and-alerts.pkt`.

**Status:** Packet Tracer file built (`09-monitoring-and-alerts.pkt` in this folder, devices cabled and configured). My test results and screenshots go in the last section after I open it and run the checks.

**Goal:** Know a device is down before a user reports it. Trigger a test alert by taking a lab device offline, then verify recovery.

**Skills:** Syslog to a server, `logging host`, interface up/down events, SNMP community basics, ping monitoring, alert and recovery logging.

## Part 1 - Send device logs to the server

Server1 (192.168.10.5) becomes the log collector.

1. On Server1, open Services > Syslog and turn it On.
2. On R1, paste `configs/R1-logging.txt`. This sends R1 log messages to Server1 and timestamps them.
3. On S1, paste `configs/S1-logging.txt`. Same for the switch.

## Part 2 - Trigger a test alert

1. Note the time. On S1, shut down Fa0/2 again (Project 8 fault file) or simply disconnect Staff-PC2's cable.
2. On Server1, open Services > Syslog. Look for the interface down message from S1 with a timestamp.
3. Also check on S1 directly: `show logging` shows the same event in the local log.
4. Bring the port back up (`configs/S1-fix.txt` from Project 8, or reconnect the cable).
5. Confirm a second syslog message records the interface coming back up. Down and up both logged is the full alert cycle.

Expected result: two timestamped events on Server1, one for the outage and one for the recovery, matching the times you acted.

## Part 3 - Ping monitor in Python

Packet Tracer devices cannot be pinged from a real laptop, so `monitor.py` in this folder is for a real network: home router, printer, NAS, or office devices you are allowed to monitor. It pings each device on a timer and writes every UP, DOWN and RECOVERED change to `monitor.log` with a timestamp.

Test it safely first:

1. Edit the `DEVICES` list in `monitor.py` to your home router address, for example 192.168.1.1, plus `127.0.0.1` for your own machine.
2. Run one check: `python monitor.py --once`
3. Run it continuously: `python monitor.py --interval 10`
4. Trigger an alert: turn off Wi-Fi or unplug the monitored device, watch for the ALERT line, then reconnect and watch for RECOVERED.
5. Press Ctrl+C to stop. Open `monitor.log` and confirm both events are recorded.

No extra libraries are needed. It uses the system `ping` command on Windows, macOS and Linux.

## What good monitoring looks like

- Every alert has a time, a device name and an address. "Something is down" is not an alert.
- Recovery is logged too, so you can prove how long the outage lasted.
- Logs live on a different device than the one that failed. A dead switch cannot send its own last message, which is why the ping monitor matters as a second check.

## Screenshots to save

- `images/01-syslog-down.png` - interface down event on Server1
- `images/02-syslog-recovery.png` - interface up event after the fix
- `images/03-monitor-alert.png` - ALERT and RECOVERED lines from monitor.py

## My results

- Date built:
- What I checked first:
- What I found:
- How I verified the fix:
- One thing I learned:

## Files

| File | What it is |
| --- | --- |
| `configs/R1-logging.txt` | R1 syslog and SNMP settings |
| `configs/S1-logging.txt` | S1 syslog settings |
| `monitor.py` | Ping monitor with up/down alert logging |
| `09-monitoring-and-alerts.pkt` | The built Packet Tracer lab, ready to open and test |
