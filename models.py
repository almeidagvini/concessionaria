from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db=SQLAlchemy()

#TABELA CLIENTE 

class Cliente(db.Model):
    __tablename__ = 'clientes'

    id=db.Column(db.Integer, primary_key=True)
    nome=db.Column(db.String(100), nullable=False)
    cpf= db.Column(db.String(14), unique=True, nullable=False)
    endereco=db.Column(db.String(200), nullable=False)
    telefone=db.Column(db.String(20), nullable=False)

    def __repr__(self):
        return f'<Cliente{self.nome}>'

#TABELA CARROS

class Carro(db.Model):
    __tablename__ = 'carros'

    id=db.Column(db.Integer, primary_key=True)
    marca=db.Column(db.String(50), nullable=False)
    modelo=db.Column(db.String(100), nullable=False)
    ano=db.Column(db.Integer, nullable=False)
    cor=db.Column(db.String(30), nullable=False)
    preco = db.Column(db.Numeric(10, 2), nullable=False)
    #False= disponivel
    #True= vendido 
    vendido=db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f'<Carro{self.marca} {self.modelo}>'

#TABELA VENDAS 

class Venda(db.Model):
    __tablename__ = 'vendas'

    id=db.Column(db.Integer, primary_key=True)

    cliente_id=db.Column(
        db.Integer,
        db.ForeignKey('clientes.id'),
        nullable=False
    )

    carro_id=db.Column(
        db.Integer,
        db.ForeignKey('carros.id'),
        nullable=False
    )

    pagamento = db.Column(db.String(30), nullable=False)

    data=db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    cliente=db.relationship('Cliente')
    carro=db.relationship('Carro')

    def __repr__(self):
        return f'<Venda {self.id}>'

    