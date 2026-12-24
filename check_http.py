"""Check the service from the network namespace where this script runs."""

import json
import sys
import time
from http.client import HTTPConnection, HTTPException


def check(port):
    for attempt in range(1, 7):
        conn = HTTPConnection("127.0.0.1", port, timeout=2)
        try:
            conn.request("GET", "/")
            response = conn.getresponse()
            if response.status != 200:
                raise SystemExit(f"Expected HTTP 200, got {response.status}")
            if response.headers.get_content_type() != "application/json":
                raise SystemExit("Expected application/json")
            data = json.loads(response.read())
        except (OSError, HTTPException) as error:
            print(f"Attempt {attempt}/6 on port {port}: {error}", flush=True)
            if attempt == 6:
                raise SystemExit(f"Cannot reach http://127.0.0.1:{port}/")
            time.sleep(1)
        else:
            fields = ("time", "server", "version", "os", "python_version")
            if not isinstance(data, dict) or not all(data.get(key) for key in fields):
                raise SystemExit("Incomplete status response")
            print(f"Port {port}: HTTP 200, app {data['version']}, Python {data['python_version']}")
            return
        finally:
            conn.close()


if __name__ == "__main__":
    check(int(sys.argv[1]))
