import logging
from logging.handlers import RotatingFileHandler

def setup_logger(logfile="logs\\rpa.log"):
    logger = logging.getLogger("rpa_downloader")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        fh = RotatingFileHandler(
            logfile,
            maxBytes=5*1024*1024,
            backupCount=3,
            encoding="utf-8"
        )

        fmt = logging.Formatter(
            '%(asctime)s %(levelname)s %(message)s'
        )

        fh.setFormatter(fmt)
        logger.addHandler(fh)

        ch = logging.StreamHandler()
        ch.setFormatter(fmt)
        logger.addHandler(ch)

    return logger