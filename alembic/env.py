# alembic/env.py
# Alembic environment configuration for database migrations.
#
# Alembic compares the SQLAlchemy models (target_metadata)
# with the current database schema and generates migration scripts.
#
# HOW TO USE:
#   Generate migration: alembic revision --autogenerate -m "your description"
#   Apply migration   : alembic upgrade head
#   Rollback          : alembic downgrade -1

from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context
import os
import sys
from dotenv import load_dotenv

# ── Fix ModuleNotFoundError ───────────────────────────────────────────────────
# Add the project root to Python's search path so 'from app.xxx import yyy'
# works when alembic runs from the backend/ directory.
# sys.path.insert(0) puts it FIRST so it takes priority over installed packages.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Load .env file so DATABASE_URL and SECRET_KEY are available
load_dotenv()

# Import Base AFTER fixing sys.path — otherwise 'No module named app' error
from app.database import Base, DATABASE_URL

# Import ALL models so Alembic knows about them for autogenerate.
# If you add a new model, import it here or autogenerate won't detect it.
from app import models  # noqa: F401 — side effect import (registers models with Base)

# Alembic Config object
config = context.config
config.set_main_option("sqlalchemy.url", DATABASE_URL)

# Set up Python logging from the alembic.ini file
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# target_metadata = the schema Alembic compares the database AGAINST
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """
    Run migrations in 'offline' mode (generates SQL without connecting to DB).
    Useful for generating SQL scripts to review before applying.
    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """
    Run migrations in 'online' mode (connects to DB and applies changes directly).
    This is the normal mode used with: alembic upgrade head
    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
