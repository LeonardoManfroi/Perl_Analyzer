from core.lexer import PerlLexer
from core.parser import PerlParser

if __name__ == "__main__":
    print("=== Analisador Léxico e Sintático - Perl ===")
    print("Digite o caminho do arquivo .txt (ex: examples/exemplo_valido_1.txt):")
    path = input("> ").strip()

    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = f.read()

        lexer = PerlLexer()
        parser = PerlParser()

        tokens = list(lexer.tokenize(data))
        print("\n--- Tokens reconhecidos ---")
        for tok in tokens:
            print(tok)

        print("\n--- Análise Sintática ---")
        parser.parse(iter(tokens))
        print("\nAnálise concluída sem erros!\n")

    except FileNotFoundError:
        print("Arquivo não encontrado.")
