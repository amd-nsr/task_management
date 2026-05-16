import logging
import json

# -----------------------------
# Formatter (STRUCTURED LOGS)
# -----------------------------
class JsonFormater(logging.Formatter):
    def format(self, record: LogRecord) -> str:
        log_data = {
            "level": record.levelname,
            "message": record.getMessage(),
            "logger": record.name,
            "time": self.formatTime(record)
        }
        # attach extra fields if exist (like request_id)
        if hasattr(record, "request_id"):
            log_data["request_id"] = record.request_id

        return json.dumps(log_data)


# -----------------------------
# LOGGING SETUP
# -----------------------------
def setup_logging():
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormater)

    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    root_logger.addHandler(handler)
