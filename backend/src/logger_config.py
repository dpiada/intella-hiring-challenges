import logging


def setup_logging(level=logging.INFO):
    """
    Configure the root logger for the entire application.
    """
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


setup_logging()
