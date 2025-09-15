_catalogo_db = {}

def adicionar_produto_catalogo(nome, preco):
    """
    Adiciona um novo produto ao catálogo.
    """
    if nome in _catalogo_db:
        print(f"(Serviço Produtos) ERRO: Produto '{nome}' já existe no catálogo.")
        return False
    _catalogo_db[nome] = {'preco': preco}
    print(f"(Serviço Produtos) Produto '{nome}' adicionado ao catálogo.")
    return True

def buscar_produto_catalogo(nome):
    if nome in _catalogo_db:
        return _catalogo_db[nome]
    return None

def listar_catalogo():
    return _catalogo_db

def remover_produto_catalogo(nome):
    if nome in _catalogo_db:
        del _catalogo_db[nome]
        print(f"(Serviço Produtos) Produto '{nome}' removido do catálogo.")
        return True
    return False