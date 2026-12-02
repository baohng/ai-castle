import time
import httpx

URL = "https://api.frankfurter.dev/v2/rate/usd/abc"

TIME_OUT = 5.0 #second

start = time.perf_counter()
r = httpx.get(URL, timeout = TIME_OUT)
r.raise_for_status()
seconds = time.perf_counter() - start

print("status:", r.status_code)
print("body:", r.json())
print(f"took: {seconds:.3f} s")