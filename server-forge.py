import os
import subprocess
import urllib.request

MC_VERSION = "1.20.1"
FORGE_VERSION = "47.2.0"

INSTALLER = f"forge-{MC_VERSION}-{FORGE_VERSION}-installer.jar"
URL = f"https://maven.minecraftforge.net/net/minecraftforge/forge/{MC_VERSION}-{FORGE_VERSION}/{INSTALLER}"

SERVER_DIR = "forge-server"

def run(cmd):
    subprocess.run(cmd, check=True)

# tạo thư mục
print("📦 Tạo thư mục server...")
os.makedirs(SERVER_DIR, exist_ok=True)
os.chdir(SERVER_DIR)

# tải installer
print("⬇️ Downloading Forge...")
urllib.request.urlretrieve(URL, INSTALLER)

# cài server
print("⚙️ Installing Forge server...")
run(["java", "-jar", INSTALLER, "--installServer"])

# chấp nhận EULA
print("📜 Accepting EULA...")
with open("eula.txt", "w") as f:
    f.write("eula=true\n")

os.chmod("start.sh", 0o755)

print("✅ Done!")
print("👉 Run server with: ./start.sh")