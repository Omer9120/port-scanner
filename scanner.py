import socket
from concurrent.futures import ThreadPoolExecutor

def scan_port(host, port, timeout=3):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port))  # 0 = open, other = error code

if __name__ == "__main__":
    host = "scanme.nmap.org"
    ports = range(1, 101)

    with ThreadPoolExecutor(max_workers=50) as executor:
        results = executor.map(lambda p: scan_port(host, p), ports)

    open_ports = [p for p, code in zip(ports, results) if code == 0]
    print(f"Done. Open ports: {open_ports}")