def formatar_frase(frase):
    frase = frase.strip()

    if not frase:
        return ""

    # Coloca a primeira letra em maiúscula
    frase = frase[0].upper() + frase[1:]

    # Garante que termina com ponto
    if not frase.endswith('.'):
        frase += '.'

    return frase


# Exemplo de uso
texto = input("Digite uma frase: ")
resultado = formatar_frase(texto)
print(resultado)
