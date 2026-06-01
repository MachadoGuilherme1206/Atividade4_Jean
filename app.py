from flask import (
    Flask,
    render_template,
    request,
    redirect,
    session
)

# Importando os Repositórios criados
from database.repository import (
    UsuarioRepository,
    ProdutoRepository,
    ListaRepository,
    ListaItemRepository
)

app = Flask(__name__)
app.secret_key = 'supermercado'

# ==================================================
# LOGIN
# ==================================================
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']

        usuario = UsuarioRepository.buscar_por_email_e_senha(email, senha)

        if usuario:
            session['usuario_id'] = usuario['id']
            session['usuario_nome'] = usuario['nome']
            return redirect('/index')
        else:
            return render_template(
                'login.html',
                erro='Email ou senha inválidos'
            )

    return render_template('login.html')

# ==================================================
# CADASTRO
# ==================================================
@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        senha = request.form['senha']

        usuario_existente = UsuarioRepository.buscar_por_email(email)

        if usuario_existente:
            return render_template('cadastro.html', erro='Email já cadastrado')

        UsuarioRepository.cadastrar(nome, email, senha)
        return redirect('/')

    return render_template('cadastro.html')

# ==================================================
# INDEX / PRODUTOS
# ==================================================
@app.route('/index')
def index():
    if 'usuario_id' not in session:
        return redirect('/')

    produtos = ProdutoRepository.listar_todos()
    listas = ListaRepository.listar_por_usuario(session['usuario_id'])

    return render_template(
        'index.html',
        produtos=produtos,
        listas=listas,
        usuario=session['usuario_nome']
    )

# ==================================================
# LISTAS
# ==================================================
@app.route('/listas')
def listas():
    if 'usuario_id' not in session:
        return redirect('/')

    listas = ListaRepository.listar_por_usuario(session['usuario_id'])

    return render_template(
        'lista.html',
        listas=listas,
        usuario=session['usuario_nome']
    )

# ==================================================
# CRIAR LISTA
# ==================================================
@app.route('/criar_lista', methods=['POST'])
def criar_lista():
    if 'usuario_id' not in session:
        return redirect('/')

    nome = request.form['nome']
    ListaRepository.criar(nome, session['usuario_id'])

    return redirect('/listas')

# ==================================================
# DELETAR LISTA
# ==================================================
@app.route('/deletar_lista/<int:id>')
def deletar_lista(id):
    if 'usuario_id' not in session:
        return redirect('/')

    ListaRepository.deletar(id, session['usuario_id'])
    return redirect('/listas')

# ==================================================
# ATUALIZAR LISTA (Modificado para listar produtos)
# ==================================================
@app.route('/atualizar_lista/<int:id>', methods=['GET', 'POST'])
def atualizar_lista(id):
    if 'usuario_id' not in session:
        return redirect('/')

    if request.method == 'POST':
        nome = request.form['nome']
        ListaRepository.atualizar_nome(id, session['usuario_id'], nome)
        return redirect('/listas')

    lista = ListaRepository.buscar_por_id_e_usuario(id, session['usuario_id'])
    if not lista:
        return redirect('/listas')

    # AGORA BUSCA OS ITENS DA LISTA TAMBÉM PARA EXIBIR NA EDIÇÃO
    itens = ListaItemRepository.listar_itens_com_detalhes(id)
    return render_template('atualizar_lista.html', lista=lista, itens=itens, usuario=session['usuario_nome'])

# ==================================================
# ALTERAR QUANTIDADE DE ITEM DIRETO DA EDIÇÃO
# ==================================================
@app.route('/atualizar_quantidade_item/<int:lista_id>/<int:lista_item_id>', methods=['POST'])
def atualizar_quantidade_item(lista_id, lista_item_id):
    if 'usuario_id' not in session:
        return redirect('/')
    
    acao = request.form.get('acao') # 'aumentar', 'diminuir' ou 'deletar'
    quantidade_atual = int(request.form.get('quantidade_atual', 1))

    if acao == 'aumentar':
        nova_qtd = quantidade_atual + 1
        ListaItemRepository.atualizar_quantidade(lista_item_id, lista_id, session['usuario_id'], nova_qtd)
    elif acao == 'diminuir':
        nova_qtd = quantidade_atual - 1
        ListaItemRepository.atualizar_quantidade(lista_item_id, lista_id, session['usuario_id'], nova_qtd)
    elif acao == 'deletar':
        ListaItemRepository.remover_item_seguro(lista_item_id, lista_id, session['usuario_id'])

    # Redireciona de volta para a página de edição da lista atual
    return redirect(f'/atualizar_lista/{lista_id}')

# ==================================================
# ADICIONAR ITEM À LISTA (Modificado para aceitar quantidade inicial)
# ==================================================
@app.route('/adicionar_item', methods=['POST'])
def adicionar_item():
    if 'usuario_id' not in session:
        return redirect('/')

    item_id = request.form['item_id']
    lista_id = request.form['lista_id']
    quantidade = int(request.form.get('quantidade', 1)) # Pega a quantidade informada (padrão 1)

    lista = ListaRepository.buscar_por_id_e_usuario(lista_id, session['usuario_id'])

    if lista:
        ListaItemRepository.adicionar_ou_incrementar(lista_id, item_id, quantidade)

    return redirect('/index')

# ==================================================
# LISTA ITENS — ver itens de uma lista específica
# ==================================================
@app.route('/lista_itens/<int:lista_id>')
def lista_itens(lista_id):
    if 'usuario_id' not in session:
        return redirect('/')

    # Verifica se a lista pertence ao usuário
    lista = ListaRepository.buscar_por_id_e_usuario(lista_id, session['usuario_id'])

    if not lista:
        return redirect('/listas')

    # Busca itens da lista com detalhes
    itens = ListaItemRepository.listar_itens_com_detalhes(lista_id)

    return render_template(
        'lista_itens.html',
        lista=lista,
        itens=itens,
        usuario=session['usuario_nome']
    )

# ==================================================
# REMOVER ITEM DA LISTA
# ==================================================
@app.route('/remover_item/<int:lista_id>/<int:lista_item_id>')
def remover_item(lista_id, lista_item_id):
    if 'usuario_id' not in session:
        return redirect('/')

    ListaItemRepository.remover_item_seguro(
        lista_item_id, 
        lista_id, 
        session['usuario_id']
    )

    return redirect(f'/lista_itens/{lista_id}')

# ==================================================
# LOGOUT
# ==================================================
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

# ==================================================
# EXECUTAR
# ==================================================
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
