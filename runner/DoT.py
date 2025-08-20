import dns.query
import dns.message as dns_message

def DoT_check(hostname, ip_type="A", ip_server="1.1.1.1", port=853):
    try:
        dns_start = dns_message.make_query(hostname, ip_type)
        response = dns.query.tls(dns_start, where=ip_server , port=port)

        return response
    except Exception as e:
        print(f"{e}")
        raise e
    
print(DoT_check("www.example.com"))