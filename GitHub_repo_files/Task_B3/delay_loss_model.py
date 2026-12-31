"""B3.3 - PREDICTED (not measured) TCP throughput.
Assumptions: 100 Mbps link, MSS 1460 B, 256 KiB window, RTT = added delay
(base RTT ignored). Loss limit uses Mathis: 1.22*MSS/(RTT*sqrt(p))."""
from math import sqrt
for delay in (20, 80, 150):
    for loss in (0, 1, 3):
        rtt = delay / 1000
        limit = min(94.9, 256 * 1024 * 8 / rtt / 1e6)
        if loss:
            limit = min(limit, 1.22 * 1460 * 8 / (rtt * sqrt(loss / 100)) / 1e6)
        print(f"delay {delay:3d} ms  loss {loss}%  throughput {limit:6.2f} Mbps  "
              f"100 MB file {800 / limit:7.1f} s")
