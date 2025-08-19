import socket
import time

def resolve_system(hostname, port=None, family=socket.AF_UNSPEC):
    t0 = time.monotonic()
    try:
        infos = socket.getaddrinfo(hostname, port, family, socket.SOCK_STREAM)
        data = {}  # Will store count of addresses
        ips_seen = []

        for i, (fam, socktype, proto, canonname, sockaddr) in enumerate(infos, start=1):
            if fam == socket.AF_INET:
                fam_str = "IPv4"
            elif fam == socket.AF_INET6:
                fam_str = "IPv6"
            else:
                fam_str = "Unknown"

            data[i] = {
                'type': fam_str,
                'hostname': hostname,
                'port': port if port is not None else 0,
                'elapsed_ms': int((time.monotonic() - t0) * 1000),
                'ip': sockaddr[0]
            }

            if sockaddr[0] not in ips_seen:
                ips_seen.append(sockaddr[0])

        return data

    except Exception as e:
        return {
            'pass': False,
            'error': str(e),
            'elapsed_ms': int((time.monotonic() - t0) * 1000)
        }


# Example usage
result = resolve_system("example.com")
print(result)
