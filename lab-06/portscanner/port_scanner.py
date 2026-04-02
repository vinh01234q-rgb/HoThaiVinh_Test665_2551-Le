import socket

COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3389]

def scan_ports(target_host):
    print(f"Đang quét mục tiêu: {target_host}")
    try:
        target_ip = socket.gethostbyname(target_host)
        print(f"IP mục tiêu: {target_ip}")
        
        for port in COMMON_PORTS:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((target_ip, port))
            if result == 0:
                print(f"Port {port}: OPEN")
            sock.close()
    except Exception as e:
        print(f"Lỗi: {e}")

if __name__ == "__main__":
    target = input("Nhập tên miền hoặc IP : ")
    scan_ports(target)