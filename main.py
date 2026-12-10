import os
import sys
import subprocess
import urllib.request
import json

APP_VERSION = "1.0.0"
GITHUB_REPO = "https://github.com/pancingg12-ui/NabungIN"  # Ganti dengan repo kamu
EXE_NAME = "Nabungin.exe"

def check_and_update():
    api_url = f"https://api.github.com/repos/{GITHUB_REPO}/releases/latest"
    req = urllib.request.Request(api_url, headers={"User-Agent": "Updater-App"})

    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print("Gagal cek update:", e)
        return

    latest_tag = data.get("tag_name", "").lstrip("v")
    if not latest_tag or latest_tag == APP_VERSION:
        print("Aplikasi sudah versi terbaru.")
        return

    assets = data.get("assets", [])
    if not assets:
        return

    download_url = assets[0].get("browser_download_url")
    new_exe_path = os.path.join(os.getcwd(), "AppKamu_new.exe")
    current_exe_path = sys.executable if getattr(sys, "frozen", False) else os.path.abspath(__file__)

    print(f"Mengunduh versi {latest_tag}...")
    urllib.request.urlretrieve(download_url, new_exe_path)

    # Jalankan perintah batch singkat untuk menunggu proses lama tutup, menimpa file, lalu buka ulang
    bat_path = os.path.join(os.getcwd(), "update_helper.bat")
    bat_script = f"""@echo off
timeout /t 2 /nobreak >nul
move /y "{new_exe_path}" "{current_exe_path}" >nul
start "" "{current_exe_path}"
del "%~f0"
"""
    with open(bat_path, "w", encoding="utf-8") as f:
        f.write(bat_script)

    subprocess.Popen(["cmd", "/c", bat_path], creationflags=subprocess.CREATE_NO_WINDOW)
    sys.exit(0)

if __name__ == "__main__":
    check_and_update()
    print("Menjalankan aplikasi utama versi", APP_VERSION)