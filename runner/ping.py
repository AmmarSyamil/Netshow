import subprocess
import re

def ping(hostname, os):
    if os == 'windows':
        #windows
        result = subprocess.run(["ping", hostname, "-n", str(10)], capture_output=True, text=True)

        output = result.stdout

        loss_match = re.search(r"(\d+)% loss", output)
        loss = int(loss_match.group(1)) if loss_match else None

        rtt_match = re.search(r"Minimum = (\d+)ms, Maximum = (\d+)ms, Average = (\d+)ms", output)
        if rtt_match:
            rtt_min = int(rtt_match.group(1))
            rtt_max = int(rtt_match.group(2))
            rtt_avg = int(rtt_match.group(3))
        else:
            rtt_min = rtt_max = rtt_avg = None

        

        return loss, rtt_min, rtt_max, rtt_avg
    else:  
        #linux
        result = subprocess.Popen(["ping", "-n", "10", hostname], stdout=subprocess.PIPE, text=True)
        for line in iter(result.stdout.readline, ''):
            print(line.strip())   # print each hop as soon as it comes

        result.stdout.close()
        result.wait()
        return result.stdout
    


print(ping("google.com", "windows")) #(0, 35, 143, 78)
