from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
LOGS_DIR = ROOT_DIR / "logs"

BASE_URLS = {
    "live": "https://practicesoftwaretesting.com",
}

EXPLICIT_WAIT = 20
PAGE_LOAD_TIMEOUT = 60
WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1080
