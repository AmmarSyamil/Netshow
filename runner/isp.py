import socket
import ssl
from dns_check import dns_check as dns_resolve

dns_servers = {
    "Cloudflare": {
        "IPv4": ["1.1.1.1", "1.0.0.1"],
        "IPv6": ["2606:4700:4700::1111", "2606:4700:4700::1001"],
    },
    "Google": {
        "IPv4": ["8.8.8.8", "8.8.4.4"],
        "IPv6": ["2001:4860:4860::8888", "2001:4860:4860::8844"],
    },
    "Quad9": {
        "IPv4": ["9.9.9.9", "149.112.112.112"],
        "IPv6": ["2620:fe::fe", "2620:fe::9"],
    },
    "OpenDNS": {
        "IPv4": ["208.67.222.222", "208.67.220.220"],
        "IPv6": ["2620:119:35::35", "2620:119:53::53"],
    },
    "Comodo Secure": {"IPv4": ["8.26.56.26", "8.20.247.20"]},
    "CleanBrowsing (Family Filter)": {
        "IPv4": ["185.228.168.168", "185.228.169.168"],
        "IPv6": ["2a0d:2a00:1::", "2a0d:2a00:2::"],
    },
    "AdGuard DNS": {
        "IPv4": ["94.140.14.14", "94.140.15.15"],
        "IPv6": ["2a10:50c0::ad1:ff", "2a10:50c0::ad2:ff"],
    },
    "Default" : {
        "IPv4": None,
        "IPv6": None,
    }
}

def isp_check(hostname):

    for i in dns_servers:
        dns = dns_resolve(hostname, dns_servers=dns_servers[i]["IPv4"])
        print(i)
        print(dns,'\n')


isp_check("www.reddit.com")
# ////////////////////////////////