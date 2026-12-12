"""Simple up/down monitor for lab and home network devices.

Pings each device on a timer and logs every change of state with a
timestamp, so an outage and its recovery both leave a record.

Usage:
    python monitor.py                 # check every 30 seconds
    python monitor.py --interval 10   # check every 10 seconds
    python monitor.py --once          # one check, then exit

Edit DEVICES below for your own network. On a home network, use your
router, printer and NAS addresses. Press Ctrl+C to stop.
"""

import argparse
import platform
import subprocess
import sys
import time
from datetime import datetime

DEVICES = {
    "R1 gateway": "192.168.10.1",
    "S1 switch": "192.168.10.2",
    "Server1 DNS/intranet": "192.168.10.5",
    "Staff-PC1": "192.168.10.11",
}


def ping(host):
    """Return True if the host answers one ping."""
    flag = "-n" if platform.system().lower() == "windows" else "-c"
    timeout = ["-w", "1000"] if platform.system().lower() == "windows" else ["-W", "1"]
    try:
        result = subprocess.run(
            ["ping", flag, "1", *timeout, host],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except OSError:
        return False
    return result.returncode == 0


def log(message):
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{stamp}] {message}"
    print(line, flush=True)
    with open("monitor.log", "a", encoding="utf-8") as log_file:
        log_file.write(line + "\n")


def check_all(state):
    """Ping every device once. Log only changes, plus the first result."""
    for name, host in DEVICES.items():
        up = ping(host)
        if state.get(name) is None:
            log(f"{name} ({host}) is {'UP' if up else 'DOWN'}")
        elif up and not state[name]:
            log(f"RECOVERED: {name} ({host}) is back UP")
        elif not up and state[name]:
            log(f"ALERT: {name} ({host}) went DOWN")
        state[name] = up
    return state


def main():
    parser = argparse.ArgumentParser(description="Ping monitor with up/down alerts")
    parser.add_argument("--interval", type=int, default=30,
                        help="seconds between checks (default 30)")
    parser.add_argument("--once", action="store_true",
                        help="run one check and exit")
    args = parser.parse_args()

    state = {}
    if args.once:
        check_all(state)
        return 0

    log(f"Monitoring {len(DEVICES)} devices every {args.interval}s. Ctrl+C to stop.")
    try:
        while True:
            check_all(state)
            time.sleep(args.interval)
    except KeyboardInterrupt:
        log("Monitor stopped.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
