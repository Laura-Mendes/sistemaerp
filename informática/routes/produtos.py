from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
import os
from .models import db, Produto, Fornecedor

produtos_bp = Blueprint('produtos_bp', __name__, url_prefix='/produtos')

# Listar produtos
@produtos_bp.route('/', methods=['GET'])
def listar_produtos():
    produtos_lista = Produto.query.all()
    return render_template('produtos.html', produtos=produtos_lista)

# Novo produto
@produtos_bp.route('/novo')
def novo():
    fornecedores = Fornecedor.query.all()
    return render_template('produtos_form.html', produto=None, fornecedores=fornecedores)

# Salvar novo produto
@produtos_bp.route('/salvar', methods=['POST'])
def salvar():
    imagem = request.files.get('imagem')
    imagem_filename = ''

    if imagem and imagem.filename != '':
        imagem_filename = imagem.filename
        caminho = os.path.join(current_app.config['UPLOAD_FOLDER'], imagem_filename)
        imagem.save(caminho)

    produto = Produto(
        codigo=request.form['codigo'],
        nome_produto=request.form['nome_produto'],
        categoria=request.form['categoria'],
        preco_venda=request.form['preco_venda'],
        estoque=request.form['estoque'],
        estoque_minimo=request.form['estoque_minimo'],
        fornecedor=request.form['fornecedor'],
        marca=request.form['marca'],
        modelo=request.form['modelo'],
        garantia=request.form['garantia'],
        compatibilidade=request.form['compatibilidade'],
        peso=request.form['peso'],
        voltagem=request.form['voltagem'],
        descricao=request.form['descricao'],
        imagem=imagem_filename
    )
    db.session.add(produto)
    db.session.commit()
    flash("Produto salvo com sucesso!")
    return redirect(url_for('produtos_bp.listar_produtos'))

# Editar produto
@produtos_bp.route('/editar/<int:id>')
def editar(id):
    produto = Produto.query.get_or_404(id)
    fornecedores = Fornecedor.query.all()
    return render_template('produtos_form.html', produto=produto, fornecedores=fornecedores)

# Atualizar produto
@produtos_bp.route('/atualizar', methods=['POST'])
def atualizar():
    id = request.form['id']
    produto = Produto.query.get_or_404(id)

    produto.codigo = request.form['codigo']
    produto.nome_produto = request.form['nome_produto']
    produto.categoria = request.form['categoria']
    produto.preco_venda = request.form['preco_venda']
    produto.estoque = request.form['estoque']
    produto.estoque_minimo = request.form['estoque_minimo']
    produto.fornecedor = request.form['fornecedor']
    produto.marca = request.form['marca']
    produto.modelo = request.form['modelo']
    produto.garantia = request.form['garantia']
    produto.compatibilidade = request.form['compatibilidade']
    produto.peso = request.form['peso']
    produto.voltagem = request.form['voltagem']
    produto.descricao = request.form['descricao']

    imagem = request.files.get('imagem')
    if imagem and imagem.filename != '':
        imagem_filename = imagem.filename
        caminho = os.path.join(current_app.config['UPLOAD_FOLDER'], imagem_filename)
        imagem.save(caminho)
        produto.imagem = imagem_filename

    db.session.commit()
    flash("Produto atualizado com sucesso!")
    return redirect(url_for('produtos_bp.listar_produtos'))

# Excluir produto
@produtos_bp.route('/excluir/<int:id>')
def excluir(id):
    produto = Produto.query.get_or_404(id)
    db.session.delete(produto)
    db.session.commit()
    flash("Produto excluído com sucesso!")
    return redirect(url_for('produtos_bp.listar_produtos'))