from pathlib import Path

# APPINTIWAYRA_V2
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

# data/
DATA_DIR = PROJECT_ROOT / "data"

# Solar
GHI_DIR = DATA_DIR / "GHI"
DNI_DIR = DATA_DIR / "DNI"
DIF_DIR = DATA_DIR / "DIF"
TEMP_DIR = DATA_DIR / "TEMP"

# Wind
WS80_DIR = DATA_DIR / "WS80"