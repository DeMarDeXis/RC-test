import logging
import sys


def setup_logger() -> logging.Logger:
    logger = logging.getLogger("rialcom_scraper")

    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # timestamp = pd.Timestamp.now().strftime("%Y%m%d_%H%M%S")
    # file_handler = logging.FileHandler("scraper.log", encoding="utf-8")
    # file_handler.setFormatter(formatter)
    # logger.addHandler(file_handler)

    return logger


logger = setup_logger()