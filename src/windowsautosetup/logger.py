from loguru import logger


def setup_logger(filename: str = "logs/app.log"):
    LOG_FORMAT: str = (
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | \n"
        "<level>{level: <8}</level> | \n"
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | \n"
        "<level>{message}</level>\n"
    )
    logger.remove()  # Remove default logger to avoid duplicate logs

    log: int = logger.add(
        sink=filename,
        level="INFO",
        format=LOG_FORMAT,
        encoding="UTF-8",
    )
    return log

def log(message: str, level: str = "info".lower()):
    if level == "info":
        logger.info(message)

    elif level == "warning":
        logger.warning(message)

    elif level == "error":
        logger.error(message)

    elif level == "critical":
        logger.critical(message)

    else:
        logger.info(message)  # If level is unknown
