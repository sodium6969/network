import shodan, csv, sys
api = shodan.Shodan("PASTE_KEY")                 # <-- put your API key here
q = sys.argv[1] if len(sys.argv) > 1 else "port:23 country:IN"
res = api.search(q)
print("Total found:", res['total'])
rows = []
for m in res['matches']:
    p, v = m.get('port'), list(m.get('vulns', []))
    risk = "HIGH" if (v or p in (23, 445, 3389)) else "LOW"
    fix  = {23: "disable Telnet, use SSH", 445: "block SMB", 80: "enable HTTPS"}.get(p, "update firmware")
    print(m['ip_str'], p, "risk=", risk, "CVEs=", len(v), "|", fix)
    rows.append([m['ip_str'], p, m.get('org', 'N/A'), len(v), risk, fix])
w = csv.writer(open("iot_report.csv", "w", newline=""))
w.writerow(["IP", "Port", "Org", "CVEs", "Risk", "Fix"]); w.writerows(rows)
print("Saved iot_report.csv")
