data ={
    1: {
        "type": "IPv4",
        "hostname": "example.com",
        "port": 0,
        "timeout": 3.0,
        "elapsed_ms": 42,
        "ip": "23.192.228.84",
    },
    2: {
        "type": "IPv4",
        "hostname": "example.com",
        "port": 0,
        "timeout": 3.0,
        "elapsed_ms": 42,
        "ip": "23.192.228.80",
    },
    3: {
        "type": "IPv4",
        "hostname": "example.com",
        "port": 0,
        "timeout": 3.0,
        "elapsed_ms": 42,
        "ip": "96.7.128.175",
    },
    4: {
        "type": "IPv4",
        "hostname": "example.com",
        "port": 0,
        "timeout": 3.0,
        "elapsed_ms": 42,
        "ip": "23.215.0.136",
    },
    5: {
        "type": "IPv4",
        "hostname": "example.com",
        "port": 0,
        "timeout": 3.0,
        "elapsed_ms": 42,
        "ip": "96.7.128.198",
    },
    6: {
        "type": "IPv4",
        "hostname": "example.com",
        "port": 0,
        "timeout": 3.0,
        "elapsed_ms": 42,
        "ip": "23.215.0.138",
    },
}

for i in data:
    print(data[i]["ip"])