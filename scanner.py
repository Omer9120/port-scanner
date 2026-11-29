import socket

def scan_port(host, port, timeout=3):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port))  # 0 = open, other = error code

if __name__ == "__main__":
    host = "scanme.nmap.org"
    for port in (22, 80, 443):
        code = scan_port(host, port)
        print(f"Port {port}: {'open' if code == 0 else f'not open (code {code})'}")