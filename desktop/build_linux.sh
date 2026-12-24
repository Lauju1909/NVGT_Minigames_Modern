#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

echo "Building NVGT Minigames Modern for Linux..."
python3 -m pip install -r requirements.txt
python3 -m PyInstaller --noconfirm --clean --onefile \
    --name "NVGT_Minigames_Modern_Linux" \
    --add-data "assets:assets" \
    main.py

echo "Build complete: dist/NVGT_Minigames_Modern_Linux"
