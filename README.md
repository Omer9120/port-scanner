# Port Scanner

A simple multithreaded TCP port scanner with banner grabbing, written in Python using only the standard library.

Built as a learning project to understand how TCP connections, ports, and service detection work.

## Features

- TCP connect scan using the full 3-way handshake
- Scan a single port, a list, or a range (`22,80,443` or `1-1000`)
- Multithreaded for fast scanning (configurable number of workers)
- Banner grabbing to identify the service and version on open ports
- Command-line interface with `argparse`

## Usage

```
python scanner.py <host> [-p PORTS] [-t TIMEOUT] [-w WORKERS]
```

| Option | Description | Default |
|---|---|---|
| `-p`, `--ports` | Ports to scan, e.g. `1-1000` or `22,80,443` | `1-100` |
| `-t`, `--timeout` | Seconds to wait per port | `3` |
| `-w`, `--workers` | Number of parallel threads | `50` |

### Example

```
python scanner.py scanme.nmap.org -p 20-100
```

```
Scanning scanme.nmap.org (81 ports)...
Port 22: open - SSH-2.0-OpenSSH_6.6.1p1 Ubuntu-2ubuntu2.13
Port 80: open - Server: Apache/2.4.7 (Ubuntu)
```

## How it works

1. For each port, the scanner calls `connect_ex()`. A result of `0` means the TCP handshake succeeded, so the port is open.
2. On open ports, it first listens briefly, since services like SSH send their banner immediately. If nothing arrives, it sends a small HTTP `HEAD` request, which gets a response from web servers.
3. A thread pool checks many ports in parallel, so filtered ports (which never answer) don't slow down the whole scan.

## Requirements

Python 3.8+. No external packages.

## Legal notice

Only scan systems you own or have explicit permission to test. Unauthorized port scanning may be illegal. [scanme.nmap.org](http://scanme.nmap.org) is provided by the Nmap project for testing.

## Ideas for improvement

- UDP scanning
- Output to a file (JSON/CSV)
- Service name lookup for common ports