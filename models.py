"""
Modelos do banco de dados: Usuario e Livro.
"""
from sqlalchemy import Column, String, Integer, Boolean, ForeignKey, Index
from sqlalchemy.orm import relationship

from db import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    senha = Column(String(255), nullable=False)
    ativo = Column(Boolean, default=True)

    # Relacionamento: um usuário pode ter vários livros
    livros = relationship("Livro", back_populates="dono_rel", foreign_keys="Livro.dono_id")

    def __repr__(self):
        return f"<Usuario(id={self.id}, nome='{self.nome}', email='{self.email}')>"


class Livro(Base):
    __tablename__ = "livros"

    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(255), nullable=False, index=True)
    qtde_estoque = Column(Integer, default=0)
    dono_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)

    # Relacionamento: livro pertence a um usuário
    dono_rel = relationship("Usuario", back_populates="livros", foreign_keys=[dono_id])

    __table_args__ = (
        Index("ix_livros_titulo_dono", "titulo", "dono_id"),
    )

    def __repr__(self):
        return f"<Livro(id={self.id}, titulo='{self.titulo}', estoque={self.qtde_estoque})>"
