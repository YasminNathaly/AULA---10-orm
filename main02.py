# # pip install sqlalchemy
# from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
# from sqlalchemy.orm import declarative_base, sessionmaker, relationship

# # criar base da classe
# Base = declarative_base()

# # sistema de uma rede de restaurantes
# # Um restaurante tem varios pratos no cardápio
# # cada prato pertence a apeas UM restaurante
# class Restaurante(Base):
#     __tablename__ = 'restaurantes'

#     id = Column(Integer, primary_key=True, autoincrement=True)
#     nome = Column(String(100), nullable=False) 
#     cidade = Column(String(100), nullable=False)

#     pratos = relationship('Prato', back_populates='restaurante', cascade='all, delete-orphan')
#     def __repr__(self):
#         return f'Restaurante(id={self.id}, nome={self.nome}, cidade={self.cidade})'
    
# class Prato(Base):
#     __tablename__ = 'pratos'

#     id = Column(Integer, primary_key=True, autoincrement=True)
#     nome = Column(String(100), nullable=False)
#     preco = Column(Integer, nullable=False)
#     categoria = Column(String(100), nullable=False)

#     restaurante_id = Column(Integer, ForeignKey('restaurantes.id'))
#     restaurante = relationship('Restaurante', back_populates='pratos')

#     def __repr__(self):
#         return f'Prato(id={self.id}, nome={self.nome}, preco={self.preco}, categoria={self.categoria})'
    
# # criar engine de conexão com o banco de dados
# engine = create_engine('sqlite:///restaurantes.db', echo=True)
# Base.metadata.create_all(engine)

# Session = sessionmaker(bind=engine)
# # criar as tabelas no banco de dados
# def cadatrar():
#     nome_restaurante1 = input('Digite o nome do restaurante: ').capitalize()
#     nome_restaurante2 = input('Digite o nome do restaurante: ').capitalize()

#     prato1 = input('Digite o nome do prato: ').capitalize()
#     prato2 = input('Digite o nome do prato: ').capitalize()
#     prato3 = input('Digite o nome do prato: ').capitalize()

#     # sessão
#     with Session() as session:
#         try:
#             cantina = Restaurante(nome=nome_restaurante1, cidade='São Paulo')
#             sushi = Restaurante(nome=nome_restaurante2, cidade='Santa Catarina')
#             # opção 1: vincular pelo atributo restaurante
#             prato_cantina1 = Prato(nome=prato1, preco=float(input('Digite o preço do prato: ')),
#                                     categoria='Entrada', restaurante=cantina)
#             prato_cantina2 = Prato(nome=prato2, preco=float(input('Digite o preço do prato: ')),
#                                     categoria='Prato Principal', restaurante=cantina)
#             prato_cantina3 = Prato(nome=prato3, preco=float(input('Digite o preço do prato: ')),
#                                     categoria='Sobremesa', restaurante=cantina) 
#             # opção 2: vincular pelo .append()
#             cantina.pratos.append(Prato(nome=prato1, preco=10, categoria='Entrada'))
#             cantina.pratos.append(Prato(nome=prato2, preco=20, categoria='Prato Principal'))
#             cantina.pratos.append(Prato(nome=prato3, preco=30, categoria='Sobremesa'))
#             session.add(cantina)
#             session.add(sushi)
#             session.commit()
#             print(f"restaurante e pratos cadastrados")

#         except Exception as erro:
#             print(f'Erro ao cadastrar: {erro}')
#             session.rollback()
# cadastrar()

# pip install sqlalchemy
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

#Criar base da classe
Base = declarative_base()

# Sistema de uma rede de restaurantes.
# Um restaurante tem vários Pratos no cardápio
# Cada prato pertence a apenas UM restaurante

# CODIGO DO PROFESSOR
class Restaurante(Base):
    __tablename__ = "restaurantes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    cidade = Column(String(100), nullable=False)

    pratos = relationship("Prato", back_populates="restaurante", cascade="all, delete-orphan")

    def __repr__(self):
        return f"- Restaurante = id: {self.id} - nome: {self.nome}"

class Prato(Base):
    __tablename__ = "pratos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    preco = Column(Float, nullable=False)
    categoria = Column(String(50))

    restaurante_id = Column(Integer, ForeignKey("restaurantes.id"))
    restaurante = relationship("Restaurante", back_populates="pratos")

    def __repr__(self):
        return f"- Prato = id: {self.id} - nome: {self.nome} - preço: {self.preco}"
   

#Conexão com db
engine = create_engine("sqlite:///restaurantes.db")

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
 

def cadastrar():
    with Session() as session:
        try:
            cantina = Restaurante(nome=input("Digite o nome do seu restaurante: ").capitalize(), cidade="São Paulo")
            sushi = Restaurante(nome=input("Digite o nome do seu restaurante: ").capitalize(), cidade="Santa Catarina")

            # opção 1 - vincular pelo atributo restaurante=
            prato_cantina1 = Prato(nome=input("Digite o nome do prato1: ").capitalize(),
                                   preco=float(input(f"Digite o preço do prato: ")),
                                   categoria=input(f"Digite a categoria do prato: "),
                                   restaurante=cantina
                                   )
            prato_cantina2 = Prato(nome=input("Digite o nome do prato2: ").capitalize(),
                                   preco=float(input("Digite o preço: ")),
                                   categoria=input("Digite a categoria do prato: "),
                                   restaurante=cantina
                                   )
            # opção 2 - vincular pelo .append()
            prato_sushi = Prato(
                                nome=input("Digite o nome do prato3: ").capitalize(),
                                preco=float(input("Digite o preço: ")),
                                categoria=input("Digite a categoria do prato: "),
            )
            sushi.pratos.append(prato_sushi)

            session.add_all([cantina, sushi])
            session.commit()
            print("Restaurantes e pratos cadastrados!")

        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")

cadastrar()

def atualizar():
    with Session() as session:
        try:
            sushi = session.query(Restaurante).filter_by(nome="Sushi do bom").first()
            pudim = session.query(Prato).filter_by(nome="Pudim de leite").first()
            print(f'\nAntes - pudim pertence a {pudim.restaurante.nome}')
            pudim.restaurante = sushi
            session.commit()
            print(f'\nDepois - pudim pertence a {pudim.restaurante.nome}')
        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")

atualizar()

def deletar():
    with Session() as session:
        try:
            buscar_cantina = session.query(Restaurante).filter_by(nome="Cantina do Zé").first()
            session.delete(buscar_cantina)
            session.commit()
            print(f"Restaurante {buscar_cantina.nome} deletado com sucesso!")
        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")
# deletar()

def listar():
    with Session() as session:
        try:
            # Restaurantes > seus pratos
            restaturantes = session.query(Restaurante).all()
            for rest in restaturantes:
                print(f"\n{rest.nome} - {rest.cidade}")

            # Pratos > seu restaurante
            print("\nTodos os pratos")
            pratos = session.query(Prato).all()
            for prato in pratos:
                print(f"{prato.nome} - R$ {prato.preco}")
        except Exception as erro:
            session.rollback()
            print(f"Ocorreu um erro {erro}")

listar()
