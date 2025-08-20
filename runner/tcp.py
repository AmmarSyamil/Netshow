import socket, time


def tcp_check(address, port,  timeout=5):
    try:

        tcp = socket.create_connection((address,port), timeout)

        return tcp
    except socket.timeout:
        raise "Connection timed out"
    except Exception as e:
        raise e
    
# print(resolve_system("example.com", 80))
    
