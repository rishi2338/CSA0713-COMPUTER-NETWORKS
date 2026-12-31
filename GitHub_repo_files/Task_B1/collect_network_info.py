"""Run the B1.1/B1.2 commands on this computer and save the raw output.

Usage:  python collect_network_info.py LOCAL_IP INDIA_HOST FOREIGN_HOST
Run it twice (two different times of day).
"""
import datetime
import platform
import subprocess
import sys

def run(cmd, out):
    out.write(f"\n$ {' '.join(cmd)}\n")
    print("running:", " ".join(cmd))
    try:
        r = subprocess.run(cmd, capture_output=True, text=True,
                           errors="replace", timeout=300)
        out.write(r.stdout + r.stderr)
    except (OSError, subprocess.TimeoutExpired) as exc:
        out.write(f"could not run: {exc}\n")

def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    windows = platform.system() == "Windows"
    name = f"b1_{datetime.datetime.now():%Y%m%d_%H%M}.txt"
    with open(name, "w", encoding="utf-8") as out:
        out.write(f"{platform.platform()} | Python {platform.python_version()}\n")
        config = ([["ipconfig", "/all"], ["netsh", "wlan", "show", "interfaces"],
                   ["getmac", "/v"]] if windows
                  else [["ip", "addr"], ["ip", "route"], ["cat", "/etc/resolv.conf"]])
        for cmd in config:
            run(cmd, out)
        for host in sys.argv[1:]:
            run(["ping", "-n" if windows else "-c", "30", host], out)
            run(["tracert" if windows else "traceroute", host], out)
    print("saved", name)

if __name__ == "__main__":
    main()
