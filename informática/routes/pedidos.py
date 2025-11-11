from flask import Blueprint, render_template, request, redirect, url_for, flash
from routes.models import db, Pedido, ItemPedido, Cliente, Produto
from sqlalchemy.orm import joinedload
from flask import jsonify

# JSON = enviar e receber dados entre backend e frontend sem recarregar a pagina varias vezes

# Cria um blueprint chamado pedidos_bp para agrupar rotas relacionadas a pedidos.
pedidos_bp = Blueprint('pedidos_bp', __name__)

@pedidos_bp.route('/pedidos/novo', methods=['GET', 'POST'])
def novo_pedido():
    if request.method == 'POST':
        cliente_id = request.form['cliente_id']
        # Tenta buscar no banco o cliente com aquele ID. Se não encontrar, retorna erro 404 (página não encontrada).
        cliente = Cliente.query.get_or_404(cliente_id)

        # Obtém os produtos e quantidades do form
        produto_ids = request.form.getlist('produto_id[]')
        quantidades = request.form.getlist('quantidade[]')

        # Calcula total produtos
        total_produtos = 0
        itens = []
        for pid, qtd in zip(produto_ids, quantidades):
            produto = Produto.query.get_or_404(pid)
            quantidade = int(qtd)
            preco_venda = produto.preco_venda
            total_produtos += preco_venda * quantidade
            item = ItemPedido(produto_id=produto.id, quantidade=quantidade, preco_venda=preco_venda)
            itens.append(item)

        # Calcula frete
        if cliente.cidade.lower() == 'santo andré':
            frete = 0
        elif cliente.estado.upper() == 'SP':
            frete = 10
        else:
            frete = 25

        # Calcula desconto
        desconto = 0
        if total_produtos > 500:
            desconto = total_produtos * 0.10

        pedido = Pedido(
            cliente_id=cliente.id,
            frete=frete,
            desconto=desconto,
            status='Pendente',
            itens=itens
        )

        db.session.add(pedido)
        db.session.commit()

        flash('Pedido criado com sucesso!')
        return redirect(url_for('pedidos_bp.pedidos'))

    # GET: renderiza formulário
    clientes = Cliente.query.all()
    produtos = Produto.query.all()
    return render_template('pedido_form.html', clientes=clientes, produtos=produtos)

@pedidos_bp.route('/pedidos/editar/<int:id>', methods=['GET', 'POST'])
def editar_pedido(id):
    pedido = Pedido.query.get_or_404(id)

    if request.method == 'POST':
        pedido.cliente_id = request.form['cliente_id']
        produtos_ids = request.form.getlist('produto_id[]')
        quantidades = request.form.getlist('quantidade[]')

        # Remover itens antigos
        ItemPedido.query.filter_by(pedido_id=id).delete()
        db.session.commit()

        # Recalcular total, frete e desconto
        total_produtos = 0

        for pid, qtd in zip(produtos_ids, quantidades):
            qtd_int = int(qtd)
            produto = Produto.query.get_or_404(pid)
            total_produtos += produto.preco_venda * qtd_int

            item = ItemPedido(pedido_id=id,produto_id=pid,quantidade=qtd_int,preco_venda=produto.preco_venda)
            db.session.add(item)

        # Calcular frete novamente
        cliente = Cliente.query.get_or_404(pedido.cliente_id)
        if cliente.cidade.lower() == 'santo andré':
            pedido.frete = 0
        elif cliente.estado.upper() == 'SP':
            pedido.frete = 10
        else:
            pedido.frete = 25

        # Calcular desconto novamente
        pedido.desconto = 0
        if total_produtos > 500:
            pedido.desconto = total_produtos * 0.10

        db.session.commit()
        flash("Pedido atualizado com sucesso!")
        return redirect(url_for('pedidos_bp.pedidos'))

    clientes = Cliente.query.all()
    produtos = Produto.query.all()
    itens_selecionados = {item.produto_id: item.quantidade for item in pedido.itens}
    return render_template('pedido_form.html', clientes=clientes, produtos=produtos, pedido=pedido, itens_selecionados=itens_selecionados)

@pedidos_bp.route('/pedidos/excluir/<int:id>')
def excluir_pedido(id):
    pedido = Pedido.query.get_or_404(id)

    # Excluir todos os itens do pedido antes de apagar o pedido
    ItemPedido.query.filter_by(pedido_id=id).delete()

    # Excluir o pedido
    db.session.delete(pedido)
    db.session.commit()

    flash("Pedido excluído com sucesso!")
    return redirect(url_for('pedidos_bp.pedidos'))

@pedidos_bp.route('/pedidos')
def pedidos():
    pedidos_lista = Pedido.query.options(joinedload(Pedido.cliente)).all()
    return render_template('pedidos.html', pedidos=pedidos_lista)

# Rota que calcula o frete e desconto em tempo real para exibir no frontend via AJAX,
# permitindo que o usuário veja os valores atualizados dinamicamente enquanto monta o pedido.
# Esses valores são apenas para visualização e não são gravados no banco até a finalização do pedido.
@pedidos_bp.route('/pedidos/calcula_frete')
def calcula_frete():
    try:
        total = float(request.args.get('total', 0))
        cliente_id = request.args.get('cliente_id')
        cliente = Cliente.query.get_or_404(cliente_id)

        frete = 25
        if cliente.cidade.lower() == 'santo andré':
            frete = 0
        elif cliente.estado.upper() == 'SP':
            frete = 10

        desconto = 0
        if total > 500:
            desconto = total * 0.10

        return jsonify({'frete': frete, 'desconto': desconto})
    except Exception as e:
        return jsonify({'erro': str(e)}), 400