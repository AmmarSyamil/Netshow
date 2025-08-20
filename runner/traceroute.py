import subprocess
import re
def traceroute_check(host):
    try:
        #linux
        result = subprocess.Popen(["traceroute", host], stdout=subprocess.PIPE, text=True)
        for line in iter(result.stdout.readline, ''):
            print(line.strip())   # print each hop as soon as it comes

        result.stdout.close()
        result.wait()
        return result.stdout
    except FileNotFoundError:
        #windows
        result = subprocess.run(["tracert", host], capture_output=True, text=True)
        lines = result.stdout.splitlines()

        data = []
        hop_pattern = re.compile(r"^\s*(\d+)\s+(\d+ ms|\*)\s+(\d+ ms|\*)\s+(\d+ ms|\*)\s+(.+)$")

        for line in lines:
            match = hop_pattern.match(line)
            if match:
                hop_num = int(match.group(1))
                times = [t for t in match.group(2, 3, 4) if "ms" in t]
                avg_ms = sum(int(t.replace(" ms", "")) for t in times) / len(times) if times else None
                host_info = match.group(5)

                ip_match = re.search(r"\[([0-9.]+)\]", host_info)
                ip = ip_match.group(1) if ip_match else host_info

                data.append({
                    "hop": hop_num,
                    "ip": ip,
                    "avg_ms": avg_ms
                })

        return data
    except Exception as e:
        return f"{str(e)}"


print(traceroute("google.com"))