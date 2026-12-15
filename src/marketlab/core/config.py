import os
from pathlib import Path

#Project info
APP_NAME = "MarketLab"
APP_VERSION = "0.1.0"

#Project directories
PROJECT_ROOT = Path(__file__).resolve().parents[3]

LOG_DIR = PROJECT_ROOT / "logs"
DATA_DIR = PROJECT_ROOT / "data"

#Logging configuration 
LOG_LEVEL = os.getenv("MARKETLAB_LOG_LEVEL","INFO").upper()

#System configuration 
ENVIRONMENT = os.getenv("MARKETLAB_ENV", "development")