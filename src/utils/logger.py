import sys
from loguru import logger

# Configure Loguru logger
logger.remove()  # remove default logger
logger.add(
    sys.stdout,
    colorize=True,
    format="<level>{time:YYYY-MM-DD HH:mm:ss.SSS}</level> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>"
)