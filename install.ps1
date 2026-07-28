# EXE Renamer Manager - Installer
# One-liner: irm https://raw.githubusercontent.com/YOUR_USER/exe-renamer/main/install.ps1 | iex
# Or clone and run manually

param(
    [switch]$RunApp
)

$RepoOwner = "YOUR_GITHUB_USERNAME"  # Change this to your GitHub username
$RepoName = "exe-renamer"
$Branch = "main"
$InstallDir = "$env:LOCALAPPDATA\ExeRenamer"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " EXE Renamer Manager - Installer" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Create install directory
if (!(Test-Path $InstallDir)) {
    New-Item -ItemType Directory -Path $InstallDir -Force | Out-Null
    Write-Host "[+] Created: $InstallDir" -ForegroundColor Green
} else {
    Write-Host "[~] Using existing: $InstallDir" -ForegroundColor Yellow
}

# Download files
$Files = @(
    @{Url="https://raw.githubusercontent.com/$RepoOwner/$RepoName/$Branch/ExeRenamer.py"; Name="ExeRenamer.py"},
    @{Url="https://raw.githubusercontent.com/$RepoOwner/$RepoName/$Branch/requirements.txt"; Name="requirements.txt"},
    @{Url="https://raw.githubusercontent.com/$RepoOwner/$RepoName/$Branch/run.bat"; Name="run.bat"}
)

foreach ($file in $Files) {
    $dest = Join-Path $InstallDir $file.Name
    Write-Host "Downloading $($file.Name)..." -ForegroundColor Yellow
    try {
        Invoke-WebRequest -Uri $file.Url -OutFile $dest -UseBasicParsing
        Write-Host "[+] Downloaded: $($file.Name)" -ForegroundColor Green
    } catch {
        Write-Host "[!] Failed to download $($file.Name): $_" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " Installation complete!" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To run: python $InstallDir\ExeRenamer.py" -ForegroundColor White
Write-Host ""

if ($RunApp) {
    python "$InstallDir\ExeRenamer.py"
}
