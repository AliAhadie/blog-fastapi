import logging

logging.basicConfig(level=logging.INFO)
logger=logging.getLogger(__name__)

file_handler=logging.FileHandler("app.log")
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s"))

logger.addHandler(file_handler)

