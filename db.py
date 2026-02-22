"""
Configuração do banco de dados.
Suporta SQLite por padrão e DATABASE_URL para Postgres/MySQL.
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Usa DATABASE_URL se definida, senão SQLite local
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///db.sqlite3")

# SQLite precisa de check_same_thread=False para uso com FastAPI/threading
# Postgres/MySQL não usam esse parâmetro
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False},
        echo=False,
    )
else:
    engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def init_db():
    """Cria todas as tabelas no banco de dados."""
    from models import Usuario, Livro  # noqa: F401 - import para registrar modelos
    Base.metadata.create_all(bind=engine)


def get_db():
    """Gera uma sessão para uso em contexto (ex: with get_db() as db:)."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
