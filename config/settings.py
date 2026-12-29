from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
LOGS_DIR = ROOT_DIR / "logs"
SCREENSHOTS_DIR = ROOT_DIR / "reports" / "screenshots"

BASE_URLS = {
    "live": "https://practicesoftwaretesting.com",
    "local": "http://localhost:4200",
}

EXPLICIT_WAIT = 20
PAGE_LOAD_TIMEOUT = 60
WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1080
