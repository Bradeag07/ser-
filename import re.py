import re
from collections import Counter

def ler_texto_arquivo(caminho):
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            texto = f.read()
        return texto
    except FileNotFoundError:
        print("Arquivo não encontrado.")
    except Exception as e:
        print(f"Erro ao ler o arquivo: {e}")
    return None

def contar_palavras(texto):
    palavras = re.findall(r'\b\w+\b', texto.lower())
    return palavras

def contar_frases(texto):
    frases = re.split(r'[.!?]+', texto)
    frases = [f.strip() for f in frases if f.strip()]
    return frases

def contar_tipos_caracteres(texto):
    letras = re.findall(r'[A-Za-z]', texto)
    numeros = re.findall(r'[0-9]', texto)
    pontuacoes = re.findall(r'[^\w\s]', texto)  # caracteres que não são letra, número ou espaço
    espacos = re.findall(r'\s', texto)
    return len(letras), len(numeros), len(pontuacoes), len(espacos)

def analisar_texto(texto):
    palavras = contar_palavras(texto)
    frases = contar_frases(texto)
    freq_palavras = Counter(palavras)
    mais_frequente = freq_palavras.most_common(1)[0] if freq_palavras else ("", 0)
    letras, numeros, pontuacoes, espacos = contar_tipos_caracteres(texto)

    print(f"\n=== Análise do texto ===")
    print(f"Número de palavras: {len(palavras)}")
    print(f"Número de frases: {len(frases)}")
    print("\nFrequência das palavras:")
    for palavra, freq in freq_palavras.most_common(10):  # mostra as 10 mais comuns
        print(f"  {palavra}: {freq}")
    print(f"\nPalavra mais frequente: '{mais_frequente[0]}' com {mais_frequente[1]} ocorrências")
    print("\nContagem de caracteres:")
    print(f"  Letras: {letras}")
    print(f"  Números: {numeros}")
    print(f"  Pontuações: {pontuacoes}")
    print(f"  Espaços em branco: {espacos}")

def main():
    print("Analisador de Texto\n")
    opcao = input("Quer fornecer texto via (1) digitação ou (2) arquivo? ")

    if opcao == "1":
        texto = input("Digite seu texto:\n")
    elif opcao == "2":
        caminho = input("Informe o caminho do arquivo: ")
        texto = ler_texto_arquivo(caminho)
        if texto is None:
            return
    else:
        print("Opção inválida.")
        return

    analisar_texto(texto)

if __name__ == "__main__":
    main()
