biến cái này thành file sh:
import json
import os
import requests

INDEX_FILE = "modrinth.index.json"
OUTPUT_DIR = "mods"

os.makedirs(OUTPUT_DIR, exist_ok=True)

with open(INDEX_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

files = data.get("files", [])

for file in files:
    env = file.get("env", {})
    
    # ❌ bỏ mod client-only (tránh crash server)
    if env.get("server") == "unsupported":
        continue

    downloads = file.get("downloads", [])
    path = file.get("path", "unknown.jar")

    if not downloads:
        print(f"❌ No download link: {path}")
        continue

    url = downloads[0]
    filename = os.path.basename(path)
    filepath = os.path.join(OUTPUT_DIR, filename)

    print(f"⬇️ Downloading {filename}...")

    try:
        r = requests.get(url, timeout=15)
        r.raise_for_status()

        with open(filepath, "wb") as out:
            out.write(r.content)

        print(f"✅ Done: {filename}")

    except Exception as e:
        print(f"💀 Failed: {filename} -> {e}")

print("✅ Done!")
print("👉 Do the next steps!")