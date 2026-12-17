#!/usr/bin/env python3
"""
setup_tools.py — Auto-downloads Rhubarb Lip Sync v1.14.0 into ./tools/rhubarb/
and verifies FFmpeg & Node.js availability.
"""
import platform
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
RHUBARB_DIR = TOOLS_DIR / "rhubarb"


def check_cmd(name: str) -> str | None:
    return shutil.which(name)


def install_rhubarb():
    sys_name = platform.system().lower()
    if "windows" in sys_name:
        url = "https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Windows.zip"
        exe_name = "rhubarb.exe"
    elif "darwin" in sys_name:
        url = "https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-macOS.zip"
        exe_name = "rhubarb"
    else:
        url = "https://github.com/DanielSWolf/rhubarb-lip-sync/releases/download/v1.14.0/Rhubarb-Lip-Sync-1.14.0-Linux.zip"
        exe_name = "rhubarb"

    exe_path = RHUBARB_DIR / exe_name
    if exe_path.exists():
        print(f"[OK] Rhubarb already installed: {exe_path}")
        return

    TOOLS_DIR.mkdir(parents=True, exist_ok=True)
    zip_path = TOOLS_DIR / "rhubarb.zip"
    print(f"[INFO] Downloading Rhubarb Lip Sync v1.14.0 from {url} ...")
    urllib.request.urlretrieve(url, zip_path)

    extract_tmp = TOOLS_DIR / "_rhubarb_tmp"
    if extract_tmp.exists():
        shutil.rmtree(extract_tmp)
    with zipfile.ZipFile(zip_path, "r") as zf:
        zf.extractall(extract_tmp)

    inner = next(p for p in extract_tmp.iterdir() if p.is_dir())
    if RHUBARB_DIR.exists():
        shutil.rmtree(RHUBARB_DIR)
    shutil.move(str(inner), str(RHUBARB_DIR))
    zip_path.unlink(missing_ok=True)
    shutil.rmtree(extract_tmp, ignore_errors=True)
    print(f"[OK] Installed Rhubarb Lip Sync v1.14.0 -> {exe_path}")


def main():
    print("=== Mascot Explainer Studio — Environment Check ===")
    for cmd in ("ffmpeg", "ffprobe", "node", "npm"):
        found = check_cmd(cmd)
        print(f"  {cmd:8s}: {'OK -> ' + found if found else 'MISSING (please install and add to PATH)'}")
    install_rhubarb()
    print("Setup complete!")


if __name__ == "__main__":
    main()
