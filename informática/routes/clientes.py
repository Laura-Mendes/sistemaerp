from flask import Blueprint, render_template, request, redirect, url_for, flash
from .models import db, Cliente

# Cria um blueprint chamado clientes_bp para agrupar rotas relacionadas a clientes
clientes_bp = Blueprint('clientes_bp', __name__, url_prefix='/clientes')

# Listar clientes
@clientes_bp.route('/', methods=['GET'])
def listar_clientes():
    clientes_lista = Cliente.query.all()
    return render_template('clientes.html', clientes=clientes_lista)

# Novo cliente
@clientes_bp.route('/novo')
def novo():
    return render_template('clientes_form.html', clientes=None)

# Salvar novo cliente
@clientes_bp.route('/salvar', methods=['POST'])
def salvar():
    tipo_pessoa = request.form['tipo_pessoa']
    cpf_cnpj = request.form['cpf_cnpj']
    telefone = request.form['telefone']
    abertura_nascimento = request.form['abertura_nascimento']
    email = request.form['email']
    nome_razao = request.form['nome_razao']
    logradouro = request.form['logradouro']
    bairro = request.form['bairro']
    cidade = request.form['cidade']
    estado = request.form['estado']

    cliente = Cliente(
        tipo_pessoa=tipo_pessoa,
        cpf_cnpj=cpf_cnpj,
        telefone=telefone,
        abertura_nascimento=abertura_nascimento,
        email=email,
        nome_razao=nome_razao,
        logradouro=logradouro,
        bairro=bairro,
        cidade=cidade,
        estado=estado
    )

    db.session.add(cliente)
    db.session.commit()
    flash("Cliente cadastrado com sucesso!")
    return redirect(url_for('clientes_bp.listar_clientes'))

# Editar cliente
@clientes_bp.route('/editar/<int:id>')
def editar(id):
    cliente = Cliente.query.get_or_404(id)
    return render_template('clientes_form.html', cliente=cliente)

# Atualizar cliente
@clientes_bp.route('/atualizar', methods=['POST'])
def atualizar():
    id = request.form['id']
    cliente = Cliente.query.get_or_404(id)

    cliente.tipo_pessoa = request.form['tipo_pessoa']
    cliente.cpf_cnpj = request.form['cpf_cnpj']
    cliente.telefone = request.form['telefone']
    cliente.abertura_nascimento = request.form['abertura_nascimento']
    cliente.email = request.form['email']
    cliente.nome_razao = request.form['nome_razao']
    cliente.logradouro = request.form['logradouro']
    cliente.bairro = request.form['bairro']
    cliente.cidade = request.form['cidade']
    cliente.estado = request.form['estado']
    db.session.commit()
    flash("Cliente atualizado com sucesso!")
    return redirect(url_for('clientes_bp.listar_clientes'))

# Excluir cliente
@clientes_bp.route('/excluir/<int:id>')
def excluir(id):
    cliente = Cliente.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()
    flash("Cliente excluído com sucesso!")
    return redirect(url_for('clientes_bp.listar_clientes'))
