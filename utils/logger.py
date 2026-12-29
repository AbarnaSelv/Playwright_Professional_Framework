
import logging
from pathlib import Path


# Create logs folder
log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(log_dir / "automation.log"),
        logging.StreamHandler()
    ]
)


# Create logger
logger = logging.getLogger(__name__)
