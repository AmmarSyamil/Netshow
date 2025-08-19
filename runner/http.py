import socket
from tls import resolve_system as tls_resolve
from tcp import resolve_system as tcp_resolve
from dns import resolve_system as dns_resolve
def resolve_system(tls, port, host):
    if type(tls) is str:
        print(type(tls))
        raise TypeError("Expected a socket, got a dict")

    request = f"GET / HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
    tls.sendall(request.encode())

    response_line = b""
    while not response_line.endswith(b"\r\n"):
        response_line += tls.recv(1)

    status_line = response_line.decode().strip()

    print(status_line)
    tls.close()
    return status_line


port = 443
hostname = "www.google.com"
dns = dns_resolve(hostname)
for i in dns:
    dns_ip = dns[i]["ip"]
    resolve_system(tls_resolve(hostname, tcp=tcp_resolve(dns_ip, port=port)), port, hostname)