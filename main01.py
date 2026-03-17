#pip install sqlalchemy
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

#Criar base da classe
Base = declarative_base()

#Tabelas do banco:
class Usuario(Base):
    __tablename__ ="usuarios"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100))

    #Relacionamento com pedidos
    pedidos = relationship("Pedido", back_populates="usuario")

    def __repr__(self):
        return f"Usuario - id={self.id}, nome={self.nome}"

class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    produto = Column(String(150))

    #Chave estrangeira
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))

    #Relacionamento
    usuario = relationship("Usuario", back_populates="pedidos")

    def __repr__(self):
        return f"Pedido - id={self.id}, produto={self.produto}"


#Conexão db
engine = create_engine("sqlite:///loja.db")

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)

session = Session()


# Criar um usuario - objeto
usuario1 = Usuario(nome="Yasmin")

# Criar os pedidos
pedido1 = Pedido(produto="Iphone 17")
pedido2 = Pedido(produto="Notebook")

# Associando pedidos ao usuario
usuario1.pedidos.append(pedido1)
usuario1.pedidos.append(pedido2)

# Salvar no banco
session.add(usuario1)
session.commit()

print(f"Usuario cadastrado: {usuario1.nome}")

#Todos os pedidos da Yasmin 
todos_usuario = session.query(Usuario).all()

for usuario in todos_usuario:
    print(f"\nNome: {usuario.nome}")
    
    for pedido in usuario.pedidos:
        print(f"Pedido: {pedido.produto}")