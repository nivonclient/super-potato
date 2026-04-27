import os
import subprocess
import urllib.request

def run(cmd):
    subprocess.run(cmd, check=True)

print("⚙️ Installing curseforge mod...")
run(["packwiz", "install", "github.com/packwiz/packwiz@latest"])
run(["go", "cf", "add", "presence-footsteps-forge"])
run(["go", "cf", "add", "worldedit"])
run(["go", "cf", "add", "the-twilight-forest"])
run(["go", "cf", "add", "mods-optimizer"])

print("✅ Done!")
print("👉 Do the next steps!")