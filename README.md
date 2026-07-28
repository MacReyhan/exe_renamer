# EXE Renamer Manager

A Python GUI application for managing EXE files in Brave Browser, VSCodium, and Helium. Features real-time status monitoring and one-click renaming.

![Preview](preview.png)

## Features

- **Real-time monitoring** - Status updates every 2 seconds
- **Three browser columns** - Brave, VSCodium, Helium
- **One-click renaming** - Rename to any available EXE name
- **Auto-refresh** - Keeps status current automatically
- **Dark theme UI** - Modern dark interface
- **GitHub integration** - Easy one-line install

## Quick Install

### PowerShell (One-liner)
```powershell
irm https://raw.githubusercontent.com/YOUR_USERNAME/exe-renamer/main/install.ps1 | iex
```

### Alternative - Direct download and run
```powershell
# Download directly
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/YOUR_USERNAME/exe-renamer/main/ExeRenamer.py" -OutFile "$env:LOCALAPPDATA\ExeRenamer\ExeRenamer.py"

# Run
python "$env:LOCALAPPDATA\ExeRenamer\ExeRenamer.py"
```

### Manual Install
```powershell
# Clone the repo
git clone https://github.com/YOUR_USERNAME/exe-renamer.git
cd exe-renamer

# Run the app
python ExeRenamer.py
# OR double-click run.bat
```

## Usage

1. Launch `ExeRenamer.py`
2. View real-time status of all three browsers
3. Click any rename button to change the EXE name
4. Status updates automatically every 2 seconds

## Managed Paths

| Browser | Directory |
|---------|-----------|
| Brave | `C:\Users\mbgaming\AppData\Local\BraveSoftware\Brave-Browser\Application` |
| VSCodium | `C:\Program Files\VSCodium` |
| Helium | `C:\Users\mbgaming\AppData\Local\imput\Helium\Application` |

## Requirements

- Python 3.7+
- tkinter (included with Python)

## Configuration

Edit `main.py` to change directories or add more browsers:

```python
class Config:
    BRAVE_DIR = Path("your/brave/path")
    # ... etc
```

## GitHub Setup

1. Create a new GitHub repository
2. Upload `main.py` (rename to `ExeRenamer.py` if needed)
3. Update `RepoOwner` in `install.ps1` to your username
4. Update the raw URL in `install.ps1`

## License

MIT License
