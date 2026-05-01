import urllib.request
import urllib.parse
import os
import zipfile
import ssl

def generate(name, deps):
    base_url = "https://start.spring.io/starter.zip"
    package_name = f"com.paybridge.{name.replace('-service', '').replace('-', '')}"
    params = {
        "type": "maven-project",
        "language": "java",
        "baseDir": name,
        "groupId": "com.paybridge",
        "artifactId": name,
        "name": name,
        "description": f"{name} for PayBridge",
        "packageName": package_name,
        "packaging": "jar",
        "javaVersion": "17",
        "dependencies": deps
    }
    
    url = f"{base_url}?{urllib.parse.urlencode(params)}"
    print(f"Downloading {name} from {url}...")
    zip_path = f"{name}.zip"
    
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req, context=ctx) as response, open(zip_path, 'wb') as out_file:
            out_file.write(response.read())
            
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(".")
            
        os.remove(zip_path)
        print(f"Generated {name} successfully.")
    except Exception as e:
        print(f"Failed to generate {name}: {e}")

services = {
    "merchant-service": "web,data-jpa,postgresql,lombok,validation,data-redis",
    "order-service": "web,data-jpa,postgresql,lombok,validation,data-redis,kafka",
    "transaction-service": "web,data-jpa,postgresql,lombok,kafka",
    "payment-service": "web,data-jpa,postgresql,lombok,validation,kafka",
    "wallet-service": "web,data-jpa,postgresql,lombok,kafka",
    "settlement-service": "web,data-jpa,postgresql,lombok,kafka",
    "webhook-service": "web,data-jpa,postgresql,lombok,kafka",
    "api-gateway": "cloud-gateway,lombok"
}

for name, deps in services.items():
    generate(name, deps)

