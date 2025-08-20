#ai code just for testing
import socket, requests, dns.resolver

def system_dns(domain):
    try: return socket.gethostbyname_ex(domain)[2]
    except Exception: return []

def doh_cloudflare(domain):
    r = requests.get("https://cloudflare-dns.com/dns-q  uery",
                     headers={"accept":"application/dns-json"},
                     params={"name":domain,"type":"A"}, timeout=5)
    r.raise_for_status()
    return [a["data"] for a in r.json().get("Answer", []) if a.get("type")==1]

def dnspython_query(domain, resolver_ip):
    r = dns.resolver.Resolver()
    r.nameservers = [resolver_ip]
    try:
        return [x.to_text() for x in r.resolve(domain, "A", lifetime=3)]
    except Exception as e:
        return ["ERROR:"+str(e)]

domain = "reddit.com"
print("System DNS:", system_dns(domain))
print("DoH Cloudflare:", doh_cloudflare(domain))
print("ISP resolver:", dnspython_query(domain, "202.65.113.54"))  # example ISP
