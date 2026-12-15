import logging

from marketlab.core.config import LOG_DIR, LOG_LEVEL

def get_logger(name:str) -> logging.Logger:

    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(LOG_LEVEL)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"

    )

    #Console Handler
    console_handler= logging.StreamHandler()
    console_handler.setFormatter(formatter)

    #File Handler
    file_handler = logging.FileHandler(
        LOG_DIR / "marketlab.log",
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)