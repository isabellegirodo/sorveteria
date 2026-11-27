from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey

from database.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String(70), nullable=False)
    email = Column("email", String(100), unique=True, nullable=False)
    senha = Column("senha", String(60), nullable=False)
    admin = Column("admin", Boolean, default=False)

    def __init__(self, nome, email, senha, admin=False):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.admin = admin

