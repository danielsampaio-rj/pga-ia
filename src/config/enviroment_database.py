"""Configuração do banco de dados local."""

import os
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

_database_host = os.getenv("DATABASE_HOST", "")
DATABASE_HOST = str((PROJECT_ROOT / _database_host).resolve()) if _database_host else ""
DATABASE_USER = os.getenv("DATABASE_USER", "")
DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD", "")
