"""Summarise ping samples and calculate packet loss."""
RTT_MS = [4.2, 5.1, 4.8, None, 6.0, 5.4, 4.9, None, 5.2, 4.4]

def summarise(samples):
    received = [x for x in samples if x is not None]
    loss = 100 * (len(samples) - len(received)) / len(samples)
    avg = sum(received) / len(received) if received else 0.0
    return loss, avg

loss, avg = summarise(RTT_MS)
print(f"packet loss {loss:.1f} %")
print(f"average RTT {avg:.2f} ms")
