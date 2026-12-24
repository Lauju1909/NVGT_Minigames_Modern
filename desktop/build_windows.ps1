$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
Write-Host "Building NVGT Minigames Modern for Windows..." -ForegroundColor Cyan

$addBin = @()
foreach ($dll in @("prism.dll", "Tolk.dll", "nvdaControllerClient64.dll")) {
    if (Test-Path $dll) {
        $addBin += "--add-binary"
        $addBin += "$dll;."
    }
}

python -m PyInstaller --noconfirm --clean --onefile --windowed `
    --name "NVGT_Minigames_Modern" `
    --add-data "assets;assets" `
    @addBin `
    main.py

Write-Host "Build complete: dist\NVGT_Minigames_Modern.exe" -ForegroundColor Green
