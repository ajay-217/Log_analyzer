import random
from datetime import datetime, timedelta

OUTPUT_FILE = "hcl_large_test.log"
TOTAL_LINES = 52000  # >50,000 as required

ips = [f"192.168.1.{i}" for i in range(10, 30)]
paths = [
    "/login", "/dashboard", "/api/data", "/profile",
    "/settings", "/reports", "/metrics", "/admin"
]
methods = ["GET", "POST"]
status_codes = [200, 200, 200, 404, 403, 401, 500, 502, 503]

start_time = datetime.now()

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    for i in range(TOTAL_LINES):
        # Insert malformed lines occasionally
        if i % 97 == 0:
            f.write("MALFORMED LOG ENTRY WITHOUT PROPER FORMAT\n")
            continue

        timestamp = (start_time + timedelta(seconds=i)).strftime("%Y-%m-%d %H:%M:%S")
        ip = random.choice(ips)
        method = random.choice(methods)
        path = random.choice(paths)
        status = random.choice(status_codes)

        line = f"{timestamp} {ip} {method} {path} {status}\n"
        f.write(line)

print(f"Generated {TOTAL_LINES} lines in {OUTPUT_FILE}")
