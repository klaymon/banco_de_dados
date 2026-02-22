"""
Exemplo de uso do banco de dados com SQLAlchemy.
Demonstra operações CRUD em Usuario e Livro.
"""
from db import SessionLocal, init_db
from models import Usuario, Livro


def main():
    # Inicializa as tabelas (cria se não existirem)
    init_db()
    print("Database initialized successfully\n")

    session = SessionLocal()

    try:
        # ========== CREATE ==========
        print("=== CREATE ===")
        user_existente = session.query(Usuario).filter(Usuario.email == "lira@email.com").first()
        if not user_existente:
            novo_usuario = Usuario(
                nome="Lira",
                email="lira@email.com",
                senha="senha_segura_123",
            )
            session.add(novo_usuario)
            session.commit()
            print(f"Criado usuário: {novo_usuario}\n")
            novo_usuario = session.query(Usuario).filter_by(email="lira@email.com").first()
        else:
            novo_usuario = user_existente
            print(f"Usuário já existe: {novo_usuario}\n")

        # Criar livro vinculado ao usuário (se ainda não existir)
        livro_existente = session.query(Livro).filter(
            Livro.titulo == "Harry Potter e a Pedra Filosofal",
            Livro.dono_id == novo_usuario.id,
        ).first()
        if not livro_existente:
            novo_livro = Livro(
                titulo="Harry Potter e a Pedra Filosofal",
                qtde_estoque=15,
                dono_id=novo_usuario.id,
            )
            session.add(novo_livro)
            session.commit()
            print(f"Criado livro: {novo_livro}\n")

        # ========== READ ==========
        print("=== READ ===")
        usuarios = session.query(Usuario).all()
        print("Usuários:", usuarios)

        livros = session.query(Livro).all()
        print("Livros:", livros)

        # Busca por email (unique)
        user = session.query(Usuario).filter(Usuario.email == "lira@email.com").first()
        print(f"\nUsuário por email: {user}")

        # Livros de um usuário (via relacionamento)
        if user:
            livros_do_usuario = session.query(Livro).filter(Livro.dono_id == user.id).all()
            print(f"Livros de {user.nome}: {livros_do_usuario}\n")

        # ========== UPDATE ==========
        print("=== UPDATE ===")
        user.ativo = False
        session.commit()
        print(f"Usuário desativado: {user}")

        livro = session.query(Livro).filter(Livro.titulo.like("%Harry Potter%")).first()
        if livro:
            livro.qtde_estoque = 20
            session.commit()
            print(f"Estoque atualizado: {livro}\n")

        # ========== DELETE (comentado - descomente para testar) ==========
        # session.delete(livro)
        # session.commit()
        # print("Livro removido.")

    except Exception as e:
        session.rollback()
        print(f"Erro: {e}")
    finally:
        session.close()


if __name__ == "__main__":
    main()
