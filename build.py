
import os
import sys
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PROJECT_NAME = "SurgeonHeart"
ENTRY_FILE = ROOT / "main.py"

EXCLUDED = {
    ".git",
    ".github",
    ".venv",
    "venv",
    "__pycache__",
    "build",
    "dist",
}

def run(command):
    subprocess.check_call(command, cwd=ROOT)

def main():
    print("\n================================")
    print("      SURGEON HEART BUILDER")
    print("================================\n")

    if not ENTRY_FILE.exists():
        print("ERROR: main.py not found!")
        sys.exit(1)

    # Install project dependencies
    requirements = ROOT / "requirements.txt"

    if requirements.exists():
        print("[1/3] Installing dependencies...")
        run([
            sys.executable, "-m", "pip",
            "install", "-r", str(requirements)
        ])

    # Install PyInstaller
    print("[2/3] Installing PyInstaller...")

    run([
        sys.executable, "-m", "pip",
        "install", "pyinstaller"
    ])

    # Build command
    command = [
        sys.executable, "-m", "PyInstaller",
        "--clean",
        "--noconfirm",
        "--onedir",
        "--windowed",
        "--name", PROJECT_NAME,
    ]

    # Automatically include project folders
    for folder in ROOT.iterdir():
        if folder.is_dir() and folder.name not in EXCLUDED:
            command.extend([
                "--add-data",
                f"{folder}{os.pathsep}{folder.name}"
            ])

    # Include standalone data files
    for file in ROOT.iterdir():
        if file.is_file() and file.suffix.lower() in {
            ".json", ".txt", ".png", ".jpg",
            ".jpeg", ".wav", ".mp3", ".ttf",
            ".otf", ".ico"
        }:
            if file.name not in {
                "requirements.txt", "README.md"
            }:
                command.extend([
                    "--add-data",
                    f"{file}{os.pathsep}."
                ])

    # Collect Pygame resources
    if "pygame" in [
        line.strip().split("==")[0].split(">=")[0]
        for line in (requirements.read_text().splitlines()
                     if requirements.exists() else [])
        if line.strip() and not line.startswith("#")
    ]:
        command.extend(["--collect-all", "pygame"])

    command.append(str(ENTRY_FILE))

    # Build
    print("[3/3] Building executable...\n")
    run(command)

    print("\n================================")
    print("       BUILD SUCCESSFUL!")
    print("================================")
    print(f"\nExecutable: dist/{PROJECT_NAME}/{PROJECT_NAME}.exe")

if __name__ == "__main__":
    main()
