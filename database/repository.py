from database.connection import get_connection

class UsuarioRepository:
    @staticmethod
    def buscar_por_email_e_senha(email, senha):
        conn = get_connection()
        cursor = conn.cursor()
        query = "SELECT * FROM usuarios WHERE email = %s AND senha = %s"
        cursor.execute(query, (email, senha))
        usuario = cursor.fetchone()
        cursor.close()
        conn.close()
        return usuario

    @staticmethod
    def buscar_por_email(email):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
        usuario = cursor.fetchone()
        cursor.close()
        conn.close()
        return usuario

    @staticmethod
    def cadastrar(nome, email, senha):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO usuarios(nome, email, senha) VALUES(%s, %s, %s)",
            (nome, email, senha)
        )
        conn.commit()
        cursor.close()
        conn.close()


class ProdutoRepository:
    @staticmethod
    def listar_todos():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT
                itens.id,
                itens.nome,
                itens.preco,
                itens.imagem
            FROM itens
            ORDER BY itens.nome ASC
        """)
        produtos = cursor.fetchall()
        cursor.close()
        conn.close()
        return produtos


class ListaRepository:
    @staticmethod
    def listar_por_usuario(usuario_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, nome, data_criacao FROM listas WHERE usuario_id = %s ORDER BY id DESC",
            (usuario_id,)
        )
        listas = cursor.fetchall()
        cursor.close()
        conn.close()
        return listas

    @staticmethod
    def criar(nome, usuario_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO listas(nome, usuario_id) VALUES(%s, %s)",
            (nome, usuario_id)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def deletar(lista_id, usuario_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM listas WHERE id = %s AND usuario_id = %s",
            (lista_id, usuario_id)
        )
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def buscar_por_id_e_usuario(lista_id, usuario_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, nome, data_criacao FROM listas WHERE id = %s AND usuario_id = %s",
            (lista_id, usuario_id)
        )
        lista = cursor.fetchone()
        cursor.close()
        conn.close()
        return lista

    @staticmethod
    def atualizar_nome(lista_id, usuario_id, novo_nome):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE listas SET nome = %s WHERE id = %s AND usuario_id = %s",
            (novo_nome, lista_id, usuario_id)
        )
        conn.commit()
        cursor.close()
        conn.close()


class ListaItemRepository:
    @staticmethod
    def listar_itens_com_detalhes(lista_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT 
                li.id AS lista_item_id,
                i.id AS item_id,
                i.nome,
                i.preco,
                i.imagem,
                li.quantidade,
                (i.preco * li.quantidade) AS subtotal
            FROM lista_itens li
            INNER JOIN itens i ON li.item_id = i.id
            WHERE li.lista_id = %s
            ORDER BY i.nome ASC
        """, (lista_id,))
        itens = cursor.fetchall()
        cursor.close()
        conn.close()
        return itens

    @staticmethod
    def buscar_por_id(lista_item_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, lista_id, item_id, quantidade FROM lista_itens WHERE id = %s",
            (lista_item_id,)
        )
        item = cursor.fetchone()
        cursor.close()
        conn.close()
        return item

    @staticmethod
    def adicionar_ou_incrementar(lista_id, item_id, quantidade_inicial=1):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            "SELECT id, quantidade FROM lista_itens WHERE lista_id = %s AND item_id = %s",
            (lista_id, item_id)
        )
        existente = cursor.fetchone()

        if existente:
            cursor.execute(
                "UPDATE lista_itens SET quantidade = quantidade + %s WHERE id = %s",
                (quantidade_inicial, existente['id'])
            )
        else:
            cursor.execute(
                "INSERT INTO lista_itens(lista_id, item_id, quantidade) VALUES(%s, %s, %s)",
                (lista_id, item_id, quantidade_inicial)
            )
            
        conn.commit()
        cursor.close()
        conn.close()

    @staticmethod
    def atualizar_quantidade(lista_item_id, lista_id, usuario_id, nova_quantidade):
        if nova_quantidade <= 0:
            ListaItemRepository.remover_item_seguro(lista_item_id, lista_id, usuario_id)
        else:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE lista_itens
                INNER JOIN listas ON lista_itens.lista_id = listas.id
                SET lista_itens.quantidade = %s
                WHERE lista_itens.id = %s
                  AND listas.id = %s
                  AND listas.usuario_id = %s
            """, (nova_quantidade, lista_item_id, lista_id, usuario_id))
            conn.commit()
            cursor.close()
            conn.close()

    @staticmethod
    def remover_item_seguro(lista_item_id, lista_id, usuario_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            DELETE lista_itens
            FROM lista_itens
            INNER JOIN listas ON lista_itens.lista_id = listas.id
            WHERE lista_itens.id = %s 
              AND listas.id = %s 
              AND listas.usuario_id = %s
        """, (lista_item_id, lista_id, usuario_id))
        conn.commit()
        cursor.close()
        conn.close()