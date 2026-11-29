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

if __name__ == "__main__":
    host = "scanme.nmap.org"
    ports = range(1, 101)

    with ThreadPoolExecutor(max_workers=50) as executor:
        results = list(executor.map(lambda p: scan_port(host, p), ports))

    for port, banner in zip(ports, results):
        if banner is not None:
            lines = banner.splitlines()
            info = next(
                (l for l in lines if l.lower().startswith("server:")),
                lines[0] if lines else "(no banner)",
            )
            print(f"Port {port}: open - {info}")