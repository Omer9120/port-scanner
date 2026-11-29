import argparse
import socket
from concurrent.futures import ThreadPoolExecutor


def grab_banner(sock):
    try:
        sock.settimeout(1)
        try:
            data = sock.recv(1024)  # services like SSH speak first
        except socket.timeout:
            data = b""
        if not data:
            sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
            data = sock.recv(1024)
        return data.decode(errors="ignore").strip()
    except OSError:
        return ""


def scan_port(host, port, timeout=3):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        if s.connect_ex((host, port)) != 0:
            return None  # port not open
        return grab_banner(s)


def parse_ports(text):
    """Turn '22,80,100-200' into a sorted list of port numbers."""
    ports = set()
    for part in text.split(","):
        if "-" in part:
            start, end = part.split("-")
            ports.update(range(int(start), int(end) + 1))
        else:
            ports.add(int(part))
    return sorted(p for p in ports if 1 <= p <= 65535)


def main():
    parser = argparse.ArgumentParser(
        description="Simple TCP port scanner with banner grabbing. "
        "Only scan systems you own or have permission to test."
    )
    parser.add_argument("host", help="target host, e.g. scanme.nmap.org")
    parser.add_argument("-p", "--ports", default="1-100",
                        help="ports to scan, e.g. 1-1000 or 22,80,443 (default: 1-100)")
    parser.add_argument("-t", "--timeout", type=float, default=3,
                        help="seconds to wait per port (default: 3)")
    parser.add_argument("-w", "--workers", type=int, default=50,
                        help="number of parallel threads (default: 50)")
    args = parser.parse_args()

    try:
        ports = parse_ports(args.ports)
    except ValueError:
        parser.error("invalid port list, use a format like 1-1000 or 22,80,443")

    print(f"Scanning {args.host} ({len(ports)} ports)...")
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        results = list(executor.map(
            lambda p: scan_port(args.host, p, args.timeout), ports))

    found = False
    for port, banner in zip(ports, results):
        if banner is not None:
            found = True
            lines = banner.splitlines()
            info = next(
                (l for l in lines if l.lower().startswith("server:")),
                lines[0] if lines else "(no banner)",
            )
            print(f"Port {port}: open - {info}")
    if not found:
        print("No open ports found.")


if __name__ == "__main__":
    main()