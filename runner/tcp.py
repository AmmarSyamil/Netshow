import socket, time


def resolve_system(address, port,  timeout=5):
    try:
        # print(f"Resolving {address}:{port} with timeout {timeout} seconds")
        # print(type(address))
        # print(type(port))
        tcp = socket.create_connection((address,port), timeout)
        # print("woii")
        # print(type(tcp))
        return tcp
    except socket.timeout:
        # print("Connection timed out tcp")
        return "Connection timed out"
    except Exception as e:
        # print(f"Error tcp: {e}")
        return e
    
