import socket

def scan_port(host, port, timeout=3):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port))  # 0 = open, other = error code

if __name__ == "__main__":
    host = "scanme.nmap.org"
    open_ports = []
    for port in range(1, 101):
        if scan_port(host, port) == 0:
            print(f"Port {port}: open")
            open_ports.append(port)
    print(f"Done. Open ports: {open_ports}")