import logging
from pathlib import Path


class Logger:

    @staticmethod
    def get_logger(name="test_logger"):

        log_dir = Path(__file__).resolve().parents[2] / "logs"
        log_dir.mkdir(exist_ok=True)

        log_file = log_dir / "test.log"

        logger = logging.getLogger(name)
        logger.setLevel(logging.INFO)

        if not logger.handlers:

            file_handler = logging.FileHandler(log_file)
            console_handler = logging.StreamHandler()

            formatter = logging.Formatter(
                "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
            )

            file_handler.setFormatter(formatter)
            console_handler.setFormatter(formatter)

            logger.addHandler(file_handler)
            logger.addHandler(console_handler)

        return logger