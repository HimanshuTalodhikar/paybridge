import urllib.request
import urllib.error

req = urllib.request.Request("http://localhost:8081/api/merchants/validate", headers={"X-API-KEY": "pk_test_d3991694-2343-4e8a-a207-b0cc2563c1d1"})
try:
    with urllib.request.urlopen(req) as response:
        print(response.read())
except urllib.error.HTTPError as e:
    print(f"Error: {e.code} {e.read()}")
