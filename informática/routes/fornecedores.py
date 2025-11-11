from flask import Blueprint, render_template, request, redirect, url_for, flash
from .models import db, Fornecedor

fornecedores_bp = Blueprint('fornecedores_bp', __name__, url_prefix='/fornecedores')

# Listar fornecedores
@fornecedores_bp.route('/', methods=['GET'])
def listar_fornecedores():
    fornecedores_lista = Fornecedor.query.all()
    return render_template('fornecedores.html', fornecedores=fornecedores_lista)

# Novo fornecedor
@fornecedores_bp.route('/novo')
def novo():
    return render_template('fornecedores_form.html', fornecedor=None)

# Salvar novo fornecedor
@fornecedores_bp.route('/salvar', methods=['POST'])
def salvar():
    nome_fornecedor = request.form['nome_fornecedor']
    cnpj = request.form['cnpj']
    telefone = request.form['telefone']
    email = request.form['email']
    logradouro = request.form['logradouro']
    bairro = request.form['bairro']
    cidade = request.form['cidade']
    estado = request.form['estado']
    razao_social = request.form['razao_social']

    fornecedor = Fornecedor(
        nome_fornecedor=nome_fornecedor,
        cnpj=cnpj,
        telefone=telefone,
        email=email,
        logradouro=logradouro,
        bairro=bairro,
        cidade=cidade,
        estado=estado,
        razao_social=razao_social
    )
    db.session.add(fornecedor)
    db.session.commit()
    flash("Fornecedor cadastrado com sucesso!")
    return redirect(url_for('fornecedores_bp.listar_fornecedores'))

# Editar fornecedor
@fornecedores_bp.route('/editar/<int:id>')
def editar(id):
    fornecedor = Fornecedor.query.get_or_404(id)
    return render_template('fornecedores_form.html', fornecedor=fornecedor)

# Atualizar fornecedor
@fornecedores_bp.route('/atualizar', methods=['POST'])
def atualizar():
    id = request.form['id']
    fornecedor = Fornecedor.query.get_or_404(id)
    fornecedor.nome_fornecedor = request.form['nome_fornecedor']
    fornecedor.cnpj = request.form['cnpj']
    fornecedor.telefone = request.form['telefone']
    fornecedor.email = request.form['email']
    fornecedor.logradouro = request.form['logradouro']
    fornecedor.bairro = request.form['bairro']
    fornecedor.cidade = request.form['cidade']
    fornecedor.estado = request.form['estado']
    fornecedor.razao_social = request.form['razao_social']
    db.session.commit()
    flash("Fornecedor atualizado com sucesso!")
    return redirect(url_for('fornecedores_bp.listar_fornecedores'))

# Excluir fornecedor
@fornecedores_bp.route('/excluir/<int:id>')
def excluir(id):
    fornecedor = Fornecedor.query.get_or_404(id)
    db.session.delete(fornecedor)
    db.session.commit()
    flash("Fornecedor excluído com sucesso!", "success")
    return redirect(url_for('fornecedores_bp.listar_fornecedores'))
