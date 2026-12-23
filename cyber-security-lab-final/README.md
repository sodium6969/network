# Cyber Security Lab — Command Guides

Each folder is one experiment and is **fully independent** — open its
`commands.txt` and follow every step from a fresh Kali Linux VM. All
installs are included.

## How to use
1. Clone this repo into your Kali VM.
2. `cd` into the experiment folder you need.
3. Open `commands.txt` and follow it step by step.
4. Some folders also contain a `.py` / `.sh` / `.rules` file — the
   `commands.txt` tells you when to run it.

## Experiments
| # | Folder | Topic |
|---|--------|-------|
| 01 | 01-kali-install | Install & configure Kali Linux |
| 02 | 02-iptables-firewall | Firewall with iptables |
| 03 | 03-vuln-scan-nessus-openvas | Vulnerability scan (OpenVAS/Nessus) |
| 04 | 04-snort-ids | Snort IDS + Wireshark |
| 05 | 05-apt-forensics | APT capture & timeline |
| 06 | 06-slowloris-dos | Slowloris DoS |
| 07 | 07-keylogger-concept | Keylogger concept, ethics, detection |
| 08 | 08-malware-analysis | Malware behaviour analysis (safe sim) |
| 09 | 09-shodan-iot | Shodan IoT scanner script |
| 10 | 10-metasploit-payload | Reverse-TCP Meterpreter (lab only) |
| 11 | 11-wireshark-plaintext-capture | FTP/HTTP plain-text capture |
| 12 | 12-exposed-services-proxylogon | Exposed services (ProxyLogon) |
| 13 | 13-slowloris-tcp-monitor | Slowloris + TCP monitoring |

## Notes
- Everything runs in an **isolated lab VM** against your **own**
  machines/localhost. Do not point these at systems you don't own.
- A command that prints nothing usually means it worked.
- Take a VM snapshot before risky experiments so you can roll back.
