"""
Script para popular o banco com dados de teste.
Execute: python scripts/seed.py
"""
import sys
import os

# Garante que o diretório raiz do projeto está no path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db import SessionLocal, init_db
from models import Usuario, Livro


def run_seed():
    """Popula o banco com usuários e livros de exemplo."""
    init_db()
    session = SessionLocal()

    try:
        # Verifica se já tem dados
        if session.query(Usuario).first():
            print("Banco já contém dados. Para repopular, delete db.sqlite3 e execute novamente.")
            return

        # Criar usuários
        usuarios = [
            Usuario(nome="Ana Silva", email="ana@email.com", senha="senha123"),
            Usuario(nome="Bruno Santos", email="bruno@email.com", senha="senha456"),
            Usuario(nome="Carla Costa", email="carla@email.com", senha="senha789"),
        ]
        for u in usuarios:
            session.add(u)
        session.commit()

        # Buscar IDs para criar livros
        ana = session.query(Usuario).filter_by(email="ana@email.com").first()
        bruno = session.query(Usuario).filter_by(email="bruno@email.com").first()

        # Criar livros
        livros = [
            Livro(titulo="O Nome do Vento", qtde_estoque=10, dono_id=ana.id),
            Livro(titulo="O Temor do Sábio", qtde_estoque=5, dono_id=ana.id),
            Livro(titulo="Dom Quixote", qtde_estoque=3, dono_id=bruno.id),
        ]
        for l in livros:
            session.add(l)
        session.commit()

        print("Seed concluído! 3 usuários e 3 livros criados.")

    except Exception as e:
        session.rollback()
        raise e
    finally:
        session.close()


if __name__ == "__main__":
    run_seed()
