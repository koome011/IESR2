import logging
import os
from datetime import datetime

# Fix Unicode logging error on Windows
logging.basicConfig(encoding='utf-8')

def setup_logger():
    os.makedirs("logs", exist_ok=True)
    
    logger = logging.getLogger("IESR_Automation")
    logger.setLevel(logging.INFO)
    
    log_file = f"logs/iesr_automation_{datetime.now().strftime('%Y%m%d')}.log"
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
    
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(logging.Formatter('%(levelname)s - %(message)s'))
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    return logger

logger = setup_logger()