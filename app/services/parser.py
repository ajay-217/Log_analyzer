import re
from app.utils.logger import logger

LOG_PATTERN = re.compile(
    r'(?P<timestamp>\S+\s+\S+)\s+'
    r'(?P<ip>\d+\.\d+\.\d+\.\d+)\s+'
    r'(?P<method>GET|POST|PUT|DELETE)\s+'
    r'(?P<path>\S+)\s+'
    r'(?P<status>\d{3})'
)

def parse_log_file(file_path: str):
    parsed_logs = []
    invalid_lines = []

    logger.info(f"Parsing log file: {file_path}")

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        for line_no, line in enumerate(f, start=1):
            match = LOG_PATTERN.search(line)
            if match:
                parsed_logs.append(match.groupdict())
            else:
                invalid_lines.append({
                    "line_number": line_no,
                    "content": line.strip()
                })
                logger.warning(f"Invalid log entry at line {line_no}: {line.strip()}")

    logger.info(
        f"Parsing completed. Valid={len(parsed_logs)}, Invalid={len(invalid_lines)}"
    )

    return parsed_logs, invalid_lines
