document.addEventListener('DOMContentLoaded', () => {
    const btnAddProduto = document.getElementById('btn-add-produto');
    const selectProduto = document.getElementById('produto_id');
    const produtosBody = document.getElementById('produtos-body');
    const totalProdutosSpan = document.getElementById('total-produtos');
    const totalGeralSpan = document.getElementById('total-final');
    const freteSpan = document.getElementById('frete');
    const descontoSpan = document.getElementById('desconto');
    const selectCliente = document.getElementById('cliente_id');

    // Função para atualizar subtotal da linha e total geral
    function atualizaSubtotal(inputQuantidade) {
        const tr = inputQuantidade.closest('tr'); // linha da tabela onde está o input
        const precoSpan = tr.querySelector('.preco'); // preço do produto nessa linha
        const subtotalSpan = tr.querySelector('.subtotal'); // onde mostrar subtotal
        const quantidade = parseInt(inputQuantidade.value) || 0; // quantidade do input
        const preco = parseFloat(precoSpan.textContent.replace(',', '.')) || 0; // preço convertido para número
        const subtotal = quantidade * preco; // calcula subtotal
        subtotalSpan.textContent = subtotal.toFixed(2).replace('.', ','); // mostra subtotal formatado com vírgula
        
        atualizaTotalGeral();
    }

    // Atualiza o total geral somando os subtotais e atualiza frete/desconto
    function atualizaTotalGeral() {
        let total = 0;
        produtosBody.querySelectorAll('tr').forEach(tr => {
            const subtotalText = tr.querySelector('.subtotal').textContent.replace(',', '.');
            total += parseFloat(subtotalText) || 0; // Soma todos os subtotais da tabela
        });
        totalProdutosSpan.textContent = total.toFixed(2).replace('.', ',');

        const clienteId = selectCliente.value;
        if (!clienteId) {
            freteSpan.textContent = '0,00';
            descontoSpan.textContent = '0,00';
            totalGeralSpan.textContent = total.toFixed(2).replace('.', ',');
            return;
        }

        fetch(`/pedidos/calcula_frete?total=${total}&cliente_id=${clienteId}`)
        .then(response => response.json())
        .then(data => {
            freteSpan.textContent = data.frete.toFixed(2).replace('.', ',');
            descontoSpan.textContent = data.desconto.toFixed(2).replace('.', ',');
            const totalFinal = total + data.frete - data.desconto;
            totalGeralSpan.textContent = totalFinal.toFixed(2).replace('.', ',');
        });
    }

    // Remove uma linha da tabela
    window.removerLinha = function(button) {
        const tr = button.closest('tr');
        tr.remove();
        atualizaTotalGeral();
    }

    // Adiciona produto na tabela
    btnAddProduto.addEventListener('click', () => {
        const selectedOption = selectProduto.options[selectProduto.selectedIndex];
        if (!selectedOption || !selectedOption.value) {
            alert('Selecione um produto antes de adicionar.');
            return;
        }

        const produtoId = selectedOption.value;
        const produtoNome = selectedOption.text;
        const preco = selectedOption.getAttribute('data-preco');
        if (!preco) {
            alert('Produto sem preço definido!');
            return;
        }

        // Verifica se o produto já está na tabela
        if ([...produtosBody.querySelectorAll('input[name="produto_id[]"]')].some(input => input.value === produtoId)) {
            alert('Produto já adicionado na lista.');
            return;
        }

        // Cria dinamicamente uma nova <tr> (linha da tabela)
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>
                <input type="hidden" name="produto_id[]" value="${produtoId}">
                ${produtoNome}
            </td>
            <td>
                <input type="number" name="quantidade[]" value="1" min="1" class="form-control quantidade-input">
            </td>
            <td>R$ <span class="preco">${parseFloat(preco).toFixed(2).replace('.', ',')}</span></td>
            <td>R$ <span class="subtotal">${parseFloat(preco).toFixed(2).replace('.', ',')}</span></td>
            <td>
                <button type="button" class="btn btn-danger btn-sm" onclick="removerLinha(this)">
                    <i class="bi bi-trash"></i>
                </button>
            </td>
        `;
        produtosBody.appendChild(tr);

        // Atualiza subtotal se trocar a quantidade
        const inputQuantidade = tr.querySelector('.quantidade-input');
        inputQuantidade.addEventListener('input', () => atualizaSubtotal(inputQuantidade));
        
        atualizaSubtotal(inputQuantidade);
    });

    // Atualiza frete e desconto ao trocar cliente
    selectCliente.addEventListener('change', () => {
        atualizaTotalGeral();
    });
});
