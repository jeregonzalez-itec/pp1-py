from logging.config import fileConfig
import os
import sys
from pathlib import Path

from sqlalchemy import engine_from_config, pool
from sqlalchemy.engine import make_url
from alembic import context
from sqlmodel import SQLModel


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from models.escaneo import EscaneoTag
from models.mascota import Mascota
from models.tagnfc import TagNFC
from models.usuario import Usuario
from models.veterinaria import Veterinaria

# ---------------------------------------------------------------------------
# Configuración de Alembic
# ---------------------------------------------------------------------------
config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Metadata de SQLModel — usada por autogenerate
target_metadata = SQLModel.metadata


def get_database_url() -> str:
    """Usa la conexión de despliegue o la URL local configurada en alembic.ini."""
    return os.getenv("DATABASE_URL") or config.get_main_option("sqlalchemy.url")


# ---------------------------------------------------------------------------
# Helpers de migración
# ---------------------------------------------------------------------------

def run_migrations_offline() -> None:
    """
    Modo offline: genera el SQL sin conexión a la base de datos.
    Útil para revisar el script antes de aplicarlo.
    """
    url = get_database_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        render_as_batch=make_url(url).get_backend_name() == "sqlite",
        compare_type=True,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """
    Modo online: se conecta a la base de datos y aplica las migraciones directamente.
    """
    section = config.get_section(config.config_ini_section, {})
    section["sqlalchemy.url"] = get_database_url()
    connectable = engine_from_config(
        section,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            render_as_batch=connection.dialect.name == "sqlite",
            compare_type=True,
        )
        with context.begin_transaction():
            context.run_migrations()


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
