from datetime import datetime
from sqlalchemy import (
    create_engine, Column, Integer, String,
    Float, DateTime, ForeignKey, Text, CheckConstraint
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

# Base do SQLAlchemy
Base = declarative_base()

# ----------------------------
# Modelos ORM
# ----------------------------

class UtilizadorORM(Base):
    __tablename__ = "utilizadores"

    id             = Column(Integer, primary_key=True, autoincrement=True)
    nome           = Column(String, nullable=False)
    email          = Column(String, nullable=False, unique=True)
    password_hash  = Column(String, nullable=False)
    role           = Column(String, nullable=False, default="operador")
    criado_em      = Column(DateTime, default=datetime.now)
    actualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    movimentos = relationship("MovimentoStockORM", back_populates="utilizador")


class CategoriaORM(Base):
    __tablename__ = "categorias"

    id             = Column(Integer, primary_key=True, autoincrement=True)
    nome           = Column(String, nullable=False, unique=True)
    descricao      = Column(Text)
    criado_em      = Column(DateTime, default=datetime.now)
    actualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    produtos = relationship("ProdutoORM", back_populates="categoria")


class FornecedorORM(Base):
    __tablename__ = "fornecedores"

    id             = Column(Integer, primary_key=True, autoincrement=True)
    nome           = Column(String, nullable=False)
    contacto       = Column(String)
    email          = Column(String)
    telefone       = Column(String)
    criado_em      = Column(DateTime, default=datetime.now)
    actualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    produtos = relationship("ProdutoORM", back_populates="fornecedor")


class ProdutoORM(Base):
    __tablename__ = "produtos"
    __table_args__ = (
        CheckConstraint("preco >= 0", name="check_preco"),
    )

    id             = Column(Integer, primary_key=True, autoincrement=True)
    nome           = Column(String, nullable=False)
    descricao      = Column(Text)
    preco          = Column(Float, nullable=False)
    stock_atual    = Column(Integer, default=0)
    stock_minimo   = Column(Integer, default=5)
    categoria_id   = Column(Integer, ForeignKey("categorias.id", ondelete="SET NULL"), nullable=True)
    fornecedor_id  = Column(Integer, ForeignKey("fornecedores.id", ondelete="SET NULL"), nullable=True)
    criado_em      = Column(DateTime, default=datetime.now)
    actualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    categoria  = relationship("CategoriaORM", back_populates="produtos")
    fornecedor = relationship("FornecedorORM", back_populates="produtos")
    movimentos = relationship("MovimentoStockORM", back_populates="produto")


class MovimentoStockORM(Base):
    __tablename__ = "movimentos_stock"
    __table_args__ = (
        CheckConstraint("tipo IN ('entrada', 'saida')", name="check_tipo"),
        CheckConstraint("quantidade > 0", name="check_quantidade"),
    )

    id             = Column(Integer, primary_key=True, autoincrement=True)
    produto_id     = Column(Integer, ForeignKey("produtos.id", ondelete="CASCADE"), nullable=False)
    tipo           = Column(String, nullable=False)
    quantidade     = Column(Integer, nullable=False)
    observacao     = Column(Text)
    utilizador_id  = Column(Integer, ForeignKey("utilizadores.id", ondelete="SET NULL"), nullable=True)
    criado_em      = Column(DateTime, default=datetime.now)
    actualizado_em = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    produto    = relationship("ProdutoORM", back_populates="movimentos")
    utilizador = relationship("UtilizadorORM", back_populates="movimentos")


# ----------------------------
# Configuração da base de dados
# ----------------------------

def criar_engine(caminho_db: str = "database/inventario.db"):
    return create_engine(f"sqlite:///{caminho_db}", echo=False)

def criar_tabelas(engine):
    Base.metadata.create_all(engine)
    print("✅ Tabelas criadas com sucesso!")

def criar_sessao(engine):
    Session = sessionmaker(bind=engine)
    return Session()


# ----------------------------
# Migração inicial (executar uma vez)
# ----------------------------
if __name__ == "__main__":
    engine = criar_engine()
    criar_tabelas(engine)
