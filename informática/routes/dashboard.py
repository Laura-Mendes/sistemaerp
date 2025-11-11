from flask import Blueprint, render_template, session, redirect, url_for
from sqlalchemy.orm import joinedload
from .models import Pedido, Cliente, Produto, ItemPedido, Fornecedor

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard')
def dashboard():
    if 'loggedin' not in session:
        return redirect(url_for('auth.login'))
    
    total_clientes = Cliente.query.count()
    total_pedidos = Pedido.query.count()
    total_produtos = Produto.query.count()
    total_fornecedores = Fornecedor.query.count()
    nome_usuario = session['nome_usuario']

    pedidos_recentes = (
        Pedido.query
        .options(
            joinedload(Pedido.cliente),
            joinedload(Pedido.itens).joinedload(ItemPedido.produto)
        )
        .order_by(Pedido.data_pedido.desc())
        .limit(6)
        .all()
    )

    return render_template(
        'dashboard.html',
        nome_usuario=nome_usuario,
        total_clientes=total_clientes,
        total_pedidos=total_pedidos,
        total_produtos=total_produtos,
        total_fornecedores=total_fornecedores,
        pedidos_recentes=pedidos_recentes
    )