#!/usr/bin/env python3

import socket

target = input("Enter target IP or hostname: ")
start_port = int(input("Start port: "))
end_port = int(input("End port: "))

print(f"\nScanning {target} from port {start_port} to {end_port}\n")

for port in range(start_port, end_port + 1):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((target, port))

        if result == 0:
            print(f"[+] Port {port} OPEN")

            try:
                sock.send(b"Hello\r\n")
                banner = sock.recv(1024).decode().strip()
                if banner:
                    print(f"    Banner: {banner}")
            except:
                pass

        sock.close()

    except KeyboardInterrupt:
        print("\nScan interrupted.")
        exit()

    except Exception:
        pass
