import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

MODEL_PATH = Path(
    os.environ.get(
        "MODEL_PATH",
        str(BASE_DIR / "app" / "ml" / "artifacts" / "smart_ticket_pipeline.joblib"),
    )
)
MIN_TEXT_LENGTH = int(os.environ.get("MIN_TEXT_LENGTH", "10"))
MAX_TEXT_LENGTH = int(os.environ.get("MAX_TEXT_LENGTH", "8000"))
