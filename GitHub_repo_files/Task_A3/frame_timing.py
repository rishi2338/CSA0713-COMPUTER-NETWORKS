"""A3.2 - Ethernet transmission time and best-case TCP goodput at 1 Gbps."""
RATE = 1_000_000_000
print(f"payload only : {1500 * 8 / RATE * 1e6:.3f} us")
wire = 8 + 14 + 1500 + 4 + 12   # preamble+SFD, header, payload, FCS, gap
print(f"on the wire  : {wire} bytes = {wire * 8 / RATE * 1e6:.3f} us")
print(f"max TCP goodput (MSS 1460): {1460 / wire * RATE / 1e6:.1f} Mbps")
