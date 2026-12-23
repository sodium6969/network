# Converts a loopback capture (LINUX_SLL2) to plain Ethernet so Snort 3 can read it.
from scapy.all import rdpcap, wrpcap, Ether
pkts = rdpcap("apt_capture.pcap")
out = []
for p in pkts:
    e = Ether(src="00:00:00:00:00:01", dst="00:00:00:00:00:02") / p.payload
    e.time = p.time
    out.append(e)
wrpcap("apt_capture_eth.pcap", out)
print("Converted", len(out), "packets to Ethernet")
