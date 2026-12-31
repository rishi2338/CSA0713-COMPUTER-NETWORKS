"""A1.3 / B4.1 - offered load and minimum uplink capacity."""
for systems in (40, 60):
    active = round(systems * 0.70)
    load = active * 3
    print(f"{systems} systems: active={active}, offered load={load} Mbps, "
          f"minimum link={load / 0.70:.0f} Mbps, "
          f"utilisation on 100 Mbps={load}%, on 1 Gbps={load / 10:.1f}%")
print(f"Hub: 100 Mbps / 28 systems = {100 / 28:.2f} Mbps each")
