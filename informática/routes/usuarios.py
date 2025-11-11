from flask import Blueprint, render_template, request, redirect, url_for, flash
from .models import db, Usuario

usuarios_bp = Blueprint('usuarios_bp', __name__, url_prefix='/usuarios')

# Listar usuarios
@usuarios_bp.route('/', methods=['GET'])
def listar_usuarios():
    usuarios_lista = Usuario.query.all()
    return render_template('usuarios.html', usuarios=usuarios_lista)

# Novo usuario
@usuarios_bp.route('/novo')
def novo():
    return render_template('usuarios_form.html', usuario=None)

# Salvar novo usuario
@usuarios_bp.route('/salvar', methods=['POST'])
def salvar():
    nome_usuario = request.form['nome_usuario']
    senha_usuario = request.form['senha_usuario']  # senha em texto puro
    tipo_usuario = request.form['tipo_usuario']

    usuario = Usuario(nome_usuario=nome_usuario, senha_usuario=senha_usuario, tipo_usuario=tipo_usuario)
    db.session.add(usuario)
    db.session.commit()
    flash("Usuário cadastrado com sucesso!")
    return redirect(url_for('usuarios_bp.listar_usuarios'))

# Editar usuario
@usuarios_bp.route('/editar/<int:id>')
def editar(id):
    usuario = Usuario.query.get_or_404(id)
    return render_template('usuarios_form.html', usuario=usuario)

# Atualizar usuario
@usuarios_bp.route('/atualizar', methods=['POST'])
def atualizar():
    id = request.form['id']
    usuario = Usuario.query.get_or_404(id)
    usuario.nome_usuario = request.form['nome_usuario']
    nova_senha = request.form['senha_usuario']
    usuario.tipo_usuario = request.form['tipo_usuario']

    if nova_senha:
        usuario.senha_usuario = nova_senha  # atualiza senha em texto puro

    db.session.commit()
    flash("Usuário atualizado com sucesso!")
    return redirect(url_for('usuarios_bp.listar_usuarios'))

# Excluir usuario
@usuarios_bp.route('/excluir/<int:id>')
def excluir(id):
    usuario = Usuario.query.get_or_404(id)
    db.session.delete(usuario)
    db.session.commit()
    flash("Usuário excluído com sucesso!", "success")
    return redirect(url_for('usuarios_bp.listar_usuarios'))
