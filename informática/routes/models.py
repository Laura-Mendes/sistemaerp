from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone
import pytz

db = SQLAlchemy()

# relationship serve para o Python entender o relacionamento entre os objetos (classes) e facilitar o acesso entre eles

class Usuario(db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    nome_usuario = db.Column(db.String(100), nullable=False)
    tipo_usuario = db.Column(db.String(100), nullable=False)
    senha_usuario = db.Column(db.String(100), nullable=False)

class Fornecedor(db.Model):
    __tablename__ = 'fornecedor'
    id = db.Column(db.Integer, primary_key=True)
    nome_fornecedor = db.Column(db.String(100), nullable=False)
    cnpj = db.Column(db.String(20), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    logradouro = db.Column(db.String(255), nullable=False)
    bairro = db.Column(db.String(100), nullable=False)
    cidade = db.Column(db.String(100), nullable=False)
    estado = db.Column(db.String(50), nullable=False)
    razao_social = db.Column(db.String(255), nullable=False)

class Cliente(db.Model):
    __tablename__ = 'clientes'
    id = db.Column(db.Integer, primary_key=True)
    tipo_pessoa = db.Column(db.String(10), nullable=False)  # 'fisica' ou 'juridica'
    cpf_cnpj = db.Column(db.String(20), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    abertura_nascimento = db.Column(db.Date, nullable=False)
    email = db.Column(db.String(100), nullable=False)
    nome_razao = db.Column(db.String(255), nullable=False)
    logradouro = db.Column(db.String(255), nullable=False)
    bairro = db.Column(db.String(100), nullable=False)
    cidade = db.Column(db.String(100), nullable=False)
    estado = db.Column(db.String(50), nullable=False)

class Produto(db.Model):
    __tablename__ = 'produtos'
    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(50), nullable=False)
    nome_produto = db.Column(db.String(255), nullable=False)
    categoria = db.Column(db.String(100), nullable=False)
    preco_venda = db.Column(db.Float, nullable=False)
    estoque = db.Column(db.Integer, nullable=False)
    estoque_minimo = db.Column(db.Integer, nullable=False)
    fornecedor = db.Column(db.String(100), nullable=False)
    marca = db.Column(db.String(100), nullable=False)
    modelo = db.Column(db.String(100), nullable=False)
    garantia = db.Column(db.String(50), nullable=False)
    compatibilidade = db.Column(db.String(255), nullable=False)
    peso = db.Column(db.String(50), nullable=False)
    voltagem = db.Column(db.String(50), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    imagem = db.Column(db.String(255), nullable=True)  # caminho da imagem

class Pedido(db.Model):
    __tablename__ = 'pedidos'
    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    data_pedido = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='Pendente')
    frete = db.Column(db.Float, default=0)
    desconto = db.Column(db.Float, default=0)
    cliente = db.relationship("Cliente", backref="pedidos")
    itens = db.relationship("ItemPedido", backref="pedido", cascade="all, delete-orphan")

# Se o fuso nao veio falando de onde é, assume que é utc e converte para utc-3 

    @property
    def data_pedido_local(self):
        fuso_brasil = pytz.timezone('America/Sao_Paulo')
        if self.data_pedido.tzinfo is None:
            data_utc = self.data_pedido.replace(tzinfo=timezone.utc)
        else:
            data_utc = self.data_pedido.astimezone(timezone.utc)
        return data_utc.astimezone(fuso_brasil)

class ItemPedido(db.Model):
    __tablename__ = 'itens_pedido'
    id = db.Column(db.Integer, primary_key=True)
    pedido_id = db.Column(db.Integer, db.ForeignKey('pedidos.id'), nullable=False)
    produto_id = db.Column(db.Integer, db.ForeignKey('produtos.id'), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    preco_venda = db.Column(db.Float, nullable=False)
    produto = db.relationship("Produto")
