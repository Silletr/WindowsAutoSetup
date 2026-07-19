from loguru import logger

LOG_FORMAT: str = (
    "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | \n"
    "<level>{level: <8}</level> | \n"
    "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | \n"
    "<level>{message}</level>\n"
)

_default_removed = False
_configured_sinks: dict[str, int] = {}  # component name -> sink id


def setup_logger(filename: str = "logs/app.log", name: str | None = None):
    """Sets up a logger that writes only to its own file"""
    global _default_removed
    name = name or filename  # each distinct filename gets its own isolated sink

    if not _default_removed:
        logger.remove()
        _default_removed = True

    if name not in _configured_sinks:
        sink_id = logger.add(
            sink=filename,
            level="INFO",
            format=LOG_FORMAT,
            encoding="UTF-8",
            filter=lambda record, _name=name: record["extra"].get("component") == _name,
        )
        _configured_sinks[name] = sink_id

    return logger.bind(component=name)  # return a logger scoped to this component


def log(bound_logger, message: str, level: str = "info"):
    level = level.lower()
    if level == "info":
        bound_logger.info(message)
    elif level == "warning":
        bound_logger.warning(message)
    elif level == "error":
        bound_logger.error(message)
    elif level == "critical":
        bound_logger.critical(message)
    else:
        bound_logger.info(message)