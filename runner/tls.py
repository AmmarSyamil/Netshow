import socket, ssl, time
from tcp import tcp_check as tcp_resolve

def tls_check(hostname, tcp, port=443, family=socket.AF_UNSPEC, timeout=3.0):
    context = ssl.create_default_context()
    
    try:
        # print(tcp)
        # print(hostname)
        tls = context.wrap_socket(tcp, server_hostname=hostname)
        # print(type(tls))
        return tls
        # with socket.create_connection((hostname, port)) as sock:
        #     with context.wrap_socket(sock, server_hostname=hostname) as ssock:
        #         print(ssock)
        #         print(ssock.version)
        #         print(ssock.getpeercert())
    except socket.timeout:
        # print("Connection timed out tls")
        # return "Connection timed out"
        raise socket.timeout("Connection timed out")
    except Exception as e:
        # print(f"Error tls: {e}")
        # return str(e)
        raise Exception(str(e))


#optional
def validation_cert(tcp):
    try:
        cert = tcp.getpeercert()
        if not cert or cert == {} or cert is None:
            raise ValueError("No certificate found")
        return cert
    except Exception as e:
        raise Exception(f"Certificate validation failed: {str(e)}")


# hostname = "example.com"
# port = 443
# timeout = 3.0
# tcp = tcp_resolve(hostname, port, timeout)
# print(resolve_system("example.com", tcp).getpeercert())
