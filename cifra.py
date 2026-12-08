# Cifra de César
# Codifica e decodifica mensagens trocando cada letra por outra
# que está um número fixo de posições à frente no alfabeto.

ALFABETO = "abcdefghijklmnopqrstuvwxyz"


def trocar_letra(letra, chave):
    """Desloca uma letra pela chave, mantendo maiúsculas e minúsculas."""
    minuscula = letra.lower()
    if minuscula not in ALFABETO:
        return letra  # espaços, números e acentos ficam iguais

    posicao = ALFABETO.index(minuscula)
    nova_posicao = (posicao + chave) % 26
    nova_letra = ALFABETO[nova_posicao]

    if letra.isupper():
        return nova_letra.upper()
    return nova_letra


def codificar(texto, chave):
    resultado = ""
    for letra in texto:
        resultado = resultado + trocar_letra(letra, chave)
    return resultado


def decodificar(texto, chave):
    return codificar(texto, -chave)


def quebrar(texto):
    """Mostra o texto com todas as 25 chaves possíveis (ataque de força bruta)."""
    for chave in range(1, 26):
        print(f"Chave {chave:2}: {decodificar(texto, chave)}")


def ler_chave():
    while True:
        valor = input("Chave (1 a 25): ").strip()
        if valor.isdigit() and 1 <= int(valor) <= 25:
            return int(valor)
        print("Chave inválida. Digite um número de 1 a 25.")


def menu():
    print("=== Cifra de César ===")
    while True:
        print()
        print("1 - Codificar mensagem")
        print("2 - Decodificar mensagem")
        print("3 - Quebrar mensagem (testar todas as chaves)")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            texto = input("Mensagem: ")
            chave = ler_chave()
            print("Codificada:", codificar(texto, chave))
        elif opcao == "2":
            texto = input("Mensagem codificada: ")
            chave = ler_chave()
            print("Original:", decodificar(texto, chave))
        elif opcao == "3":
            texto = input("Mensagem codificada: ")
            quebrar(texto)
        elif opcao == "0":
            print("Até mais!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    menu()
