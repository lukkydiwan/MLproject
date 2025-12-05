import logging
import os
from datetime import datetime

LOG_FILE = f"log_{datetime.now().strftime('%Y_%m_%d_%H_%M_%S')}.log"
LOG_PATH = os.path.join("logs", LOG_FILE)
os.makedirs("logs", exist_ok=True)

LOG_FILE_PATH = os.path.join(LOG_PATH)

logging.basicConfig(
    filename=LOG_FILE_PATH,
    format='[%(asctime)s] %(levelname)s - %(message)s',
    level=logging.INFO,

)

