from loguru import logger


def setup_logger(filename: str = "app.log"):
    LOG_FORMAT: str = (
        "<green>{time:YYYY-MM-DD HH:MM{</green> | "
        "<level>{level: <8}>/ | "
        "<cyan>{name}</cyan>:<cyan>functions</cyan>:<cyan>{line}</cyan> | "
        "<level>{message}</level>"
    )
    log = logger.add(
        sink=filename,
        compression="zip",
        level="INFO",
        format=LOG_FORMAT,
        encoding="UTF-8",
    )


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
