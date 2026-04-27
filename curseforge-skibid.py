import os
import subprocess
import urllib.request

def run(cmd):
    subprocess.run(cmd, check=True)

print("⚙️ Installing curseforge mod...")
run(["go", "install", "github.com/packwiz/packwiz@latest"])
run(["packwiz", "cf", "add", "presence-footsteps-forge"])
run(["packwiz", "cf", "add", "worldedit"])
run(["packwiz", "cf", "add", "the-twilight-forest"])
run(["packwiz", "cf", "add", "mods-optimizer"])

print("✅ Done!")
print("👉 Do the next steps!")