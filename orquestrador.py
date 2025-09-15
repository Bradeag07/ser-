# Usamos aliases (as srv_produtos) para deixar as chamadas mais claras.
import microsservico_produtos as srv_produtos
import microsservico_estoque as srv_estoque
import microsservico_produtos as srv_produtos
print("Microsserviço Produtos importado de:", srv_produtos.__file__)



def adicionar_produto(nome, quantidade, preco):
    """
    Função de alto nível que orquestra a adição de um produto,
    chamando os dois serviços em sequência.
    """
    print(f"\n--- Orquestrando: Adicionar Produto '{nome}' ---")
    # 1. Tenta adicionar ao catálogo de produtos
    sucesso_cat = srv_produtos.adicionar_produto_catalogo(nome, preco)

    # 2. Se teve sucesso, tenta inicializar o estoque
    if sucesso_cat:
        sucesso_est = srv_estoque.inicializar_estoque(nome, quantidade)

        # Se o passo 2 falhar, desfazemos o passo 1 (rollback)
        if not sucesso_est:
            print("ERRO: Falha ao inicializar estoque. Desfazendo adição ao catálogo.")
            srv_produtos.remover_produto_catalogo(nome)
            print(f"Produto '{nome}' não foi adicionado.")
        else:
            print(f"Produto '{nome}' adicionado ao sistema com sucesso.")
    else:
        print(f"Produto '{nome}' não foi adicionado.")

def listar_produtos():
    """
    Orquestra a listagem de produtos, buscando dados dos dois serviços
    e combinando as informações.
    """
    print("\n--- Orquestrando: Listar Produtos ---")
    catalogo = srv_produtos.listar_catalogo()
    if not catalogo:
        print("Estoque vazio.")
        return

    for nome, detalhes_prod in catalogo.items():
        # Para cada produto no catálogo, buscamos sua quantidade no serviço de estoque
        detalhes_est = srv_estoque.consultar_estoque(nome)
        quantidade = detalhes_est['quantidade'] if detalhes_est else 'N/D'
        preco = detalhes_prod['preco']
        print(f"- {nome}: {quantidade} unidades (R$ {preco:.2f} cada)")

def buscar_produto(nome):
    """
    Orquestra a busca por um produto específico.
    """
    print(f"\n--- Orquestrando: Buscar Produto '{nome}' ---")
    detalhes_prod = srv_produtos.buscar_produto_catalogo(nome)
    detalhes_est = srv_estoque.consultar_estoque(nome)

    if detalhes_prod and detalhes_est:
        quantidade = detalhes_est['quantidade']
        preco = detalhes_prod['preco']
        print(f"Produto '{nome}': {quantidade} unidades (R$ {preco:.2f} cada)")
    else:
        print(f"Produto '{nome}' não encontrado.")

def remover_produto(nome):
    """
    Orquestra a remoção de um produto dos dois serviços.
    """
    print(f"\n--- Orquestrando: Remover Produto '{nome}' ---")
    # A ordem importa: removemos primeiro do estoque, depois do catálogo
    removido_est = srv_estoque.remover_item_estoque(nome)
    removido_cat = srv_produtos.remover_produto_catalogo(nome)

    if removido_est and removido_cat:
        print(f"Produto '{nome}' removido do sistema.")
    else:
        print(f"Produto '{nome}' não encontrado ou remoção parcial.")

# --- Exemplo de Uso (Idêntico ao monolítico na sua chamada) ---
if __name__ == "__main__":
    while True:
        print("\nMenu de Operações:")
        print("1 - Adicionar Produto")
        print("2 - Listar Produtos")
        print("3 - Buscar Produto")
        print("4 - Atualizar Quantidade")
        print("5 - Remover Produto")
        print("0 - Sair")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            nome = input("Nome do produto: ")
            quantidade = int(input("Quantidade: "))
            preco = float(input("Preço: "))
            adicionar_produto(nome, quantidade, preco)
        elif escolha == "2":
            listar_produtos()
        elif escolha == "3":
            nome = input("Nome do produto para buscar: ")
            buscar_produto(nome)
        elif escolha == "4":
            nome = input("Nome do produto para atualizar quantidade: ")
            quantidade = int(input("Nova quantidade: "))
            srv_estoque.atualizar_quantidade(nome, quantidade)
            print("Quantidade atualizada com sucesso.")
        elif escolha == "5":
            nome = input("Nome do produto para remover: ")
            remover_produto(nome)
        elif escolha == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")
