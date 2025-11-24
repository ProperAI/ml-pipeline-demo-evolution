# src/capstone25/utils/logger_setup.py

from loguru import logger
import os, sys

_LOGGER_INITIALIZED = False

def get_logger(mode: str, base_log_dir: str="logs", local_override_level=None):
    global _LOGGER_INITIALIZED
    if not _LOGGER_INITIALIZED:
        if mode is None:
            mode = os.getenv("CONFIG_MODE",  "local") #fallback
        if log_level is None:
            log_level = os.getenv("LOG_LEVEL", "DEBUG" if mode == "local"
                                  else "INFO")
    
        os.makedirs(base_log_dir, exist_ok=True)
        log_path = os.path.join(base_log_dir, f"{mode}.log")

        logger.remove()  # remove default handler
        logger.add(sys.stderr, level=log_level)
        logger.add(log_path, rotation="10 MB", retention="7 days", level="DEBUG")

        _LOGGER_INITIALIZED = True
        logger.info(f"Logger initialized for mode: {mode}")

    return logger


