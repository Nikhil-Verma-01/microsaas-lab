"""Shared CLI logging setup."""
from __future__ import annotations

import logging
import os
from pathlib import Path

LOG_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR")


def _project_or_warning(record: logging.LogRecord) -> bool:
    return (
        record.levelno >= logging.WARNING
        or record.name == "__main__"
        or record.name.startswith("src.")
    )


def configure_logging(level: str | None = None, log_file: Path | None = None) -> None:
    level = level or os.getenv("MICROSAAS_LOG_LEVEL", "INFO").upper()
    if level not in LOG_LEVELS:
        raise ValueError(f"Invalid log level {level!r}. Choose from {', '.join(LOG_LEVELS)}.")
    handlers = [logging.StreamHandler()]
    if log_file is not None:
        log_file.parent.mkdir(parents=True, exist_ok=True)
        handlers.append(logging.FileHandler(log_file, encoding="utf-8"))
    for handler in handlers:
        handler.addFilter(_project_or_warning)
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)-7s %(name)s | %(message)s",
        datefmt="%H:%M:%S",
        handlers=handlers,
    )
