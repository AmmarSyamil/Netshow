import subprocess

def traceroute(host):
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
        result = subprocess.Popen(["tracert", host], stdout=subprocess.PIPE, text=True)
        for line in iter(result.stdout.readline, ''):
            print(line.strip())   # print each hop as soon as it comes

        result.stdout.close()
        result.wait()
        return result.stdout
    except Exception as e:
        return f"Error: {str(e)}"


print(traceroute("google.com"))