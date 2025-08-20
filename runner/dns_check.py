import socket
import time
import dns.resolver

def dns_check(hostname, port=53, family=socket.AF_UNSPEC, timeout=3.0, dns_servers=None):
    try:
        resolver = dns.resolver.Resolver()
        resolver.timeout = timeout
        resolver.lifetime = timeout
        if dns_servers:
            resolver.nameservers = dns_servers
        dns_data = resolver.resolve(hostname, 'A')
        # print(type(dns_data))
        # for data in dns_data:
        #     print("IP:", data.to_text())

        return [data.to_text() for data in dns_data]

    except Exception as e:
        raise Exception(f"DNS resolution failed for {hostname}: {str(e)}")
    except dns.resolver.NXDOMAIN:
        raise Exception(f"Domain {hostname} does not exist")
    except dns.resolver.Timeout:
        raise Exception(f"DNS resolution timed out for {hostname}")


#resolve_system(hostname="www.google.com", port=53, timeout=3.0, dns_servers=["1.1.1.1"])


