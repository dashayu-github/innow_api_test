import logging
from logging.handlers import TimedRotatingFileHandler
import os


# 日志目录
log_dir = "logs"
os.makedirs(log_dir, exist_ok=True)

log_file = os.path.join(log_dir, "api.log")


logger = logging.getLogger("api_test")
logger.setLevel(logging.INFO)

# 文件日志（每天生成一个）
file_handler = TimedRotatingFileHandler(
    log_file, when="midnight", interval=1, backupCount=7, encoding="utf-8"
)
file_handler.setFormatter(logging.Formatter(
    '%(asctime)s - %(levelname)s - %(message)s'
))

# 控制台日志
console_handler = logging.StreamHandler()
console_handler.setFormatter(logging.Formatter(
    '%(levelname)s - %(message)s'
))

logger.addHandler(file_handler)
logger.addHandler(console_handler)
