"""
Structured logging module for the RG_V3 Platform.
Generates uniform JSON logs or standard formatted console strings to support real-time metrics tracking.
"""

import json
import logging
import sys
from datetime import datetime
from typing import Dict, Any


class StructuredFormatter(logging.Formatter):
    """
    Standardized logger emitting JSON formatted events for external analytics (Grafana/Kibana).
    """

    def format(self, record: logging.LogRecord) -> str:
        log_payload: Dict[str, Any] = {
            "timestamp": datetime.utcfromtimestamp(record.created).isoformat() + "Z",
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            log_payload["exception"] = self.formatException(record.exc_info)

        # Inject extra attributes passed during log execution
        if hasattr(record, "extra_fields"):
            log_payload.update(record.extra_fields)  # type: ignore

        return json.dumps(log_payload)


def setup_logger(name: str, level: int = logging.INFO, emit_json: bool = False) -> logging.Logger:
    """
    Configure and retrieve a logger instance with consistent routing to standard output streams.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.propagate = False

    # Prevent duplicating handlers
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        if emit_json:
            handler.setFormatter(StructuredFormatter())
        else:
            handler.setFormatter(
                logging.Formatter(
                    "[%(asctime)s] [%(levelname)s] [%(name)s]: %(message)s",
                    datefmt="%Y-%m-%d %H:%M:%S"
                )
            )
        logger.addHandler(handler)

    return logger
