import logging 
from logging.handlers import RotatingFileHandler

import os, cfbd, certifi
from pathlib import Path
from sqlalchemy import text


def setup_logger():
    log_dir = Path(__file__).parent / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("cfbd_plays")
    logger.setLevel(logging.INFO)
    # Prevent duplicate handlers
    if logger.handlers:
        return logger
    handler = RotatingFileHandler(log_dir / "plays.log",maxBytes=5_000_000,
        backupCount=5,encoding="utf-8"
    )
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(message)s", datefmt="%Y-%m-%d %H:%M:%S"
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    logger.info("-" * 60)
    logger.info("Logger initialized with log file at %s", log_dir / "plays.log")
    return logger

def select_distinct(engine, query):
    with engine.begin() as conn:
        result = conn.execute(text(query))
        return sorted(result.scalars().all())
    
def select_weeks(engine, year):
    query = text(
        """SELECT DISTINCT week FROM fbs.games
        WHERE season = :year AND week IS NOT NULL
        ORDER BY week"""
        )
    with engine.connect() as conn:
        return conn.execute(query, {"year": year}).scalars().all()

def set_client():
    config = cfbd.Configuration(access_token=os.getenv("CFB_API"))
    config.ssl_ca_cert = certifi.where()
    return cfbd.ApiClient(config)