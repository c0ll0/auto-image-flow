import logging
from rich.logging import RichHandler

def setup_logger(name="AutoImageFlow"):
    """
    Sets up a configured logger with rich formatting for clear terminal output.
    """
    logging.basicConfig(
        level="INFO",
        format="%(message)s",
        datefmt="[%X]",
        handlers=[RichHandler(rich_tracebacks=True, show_path=False)]
    )

    logger = logging.getLogger(name)
    return logger

log = setup_logger()
