estoque = {}

def inicializar_estoque(nome, quantidade):
    if nome in estoque:
        print(f"(Serviço Estoque) ERRO: Produto '{nome}' já existe no estoque.")
        return False
    estoque[nome] = {'quantidade': quantidade}
    print(f"(Serviço Estoque) Estoque inicializado para '{nome}' com {quantidade} unidades.")
    return True

def consultar_estoque(nome):
    return estoque.get(nome, None)

def atualizar_quantidade(nome, nova_quantidade):
    if nome in estoque:
        estoque[nome]['quantidade'] = nova_quantidade
        print(f"(Serviço Estoque) Quantidade de '{nome}' atualizada para {nova_quantidade}.")
        return True
    print(f"(Serviço Estoque) Produto '{nome}' não encontrado.")
    return False

def remover_item_estoque(nome):
    if nome in estoque:
        del estoque[nome]
        print(f"(Serviço Estoque) Produto '{nome}' removido do estoque.")
        return True
    return False
    