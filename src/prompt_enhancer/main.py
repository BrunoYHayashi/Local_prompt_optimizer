from prompt_enhancer.config import ConfigError
from prompt_enhancer.prompt_processor import RespostaInvalidaError

def exibir_resultado(resultado:dict) -> None:
    print()
    print("Análise: ", resultado["analysis"])

    if resultado["status"] == "needs_clarification":
        print("\nPreciso de mais informações:")
        for pergunta in resultado["questions"]:
            print(f"- {pergunta}")
    else:
        print("\nPrompt final:")
        print(resultado["improved_prompt"])

def main() -> None:
    texto = input("Digite seu prompt: ").strip()

    if not texto:
        print("Entrada vazia. Digite um texto para aprimorar")
        return

    try:
        resultado = aprimorar_prompt(texto)
    except ConfigError as erro:
        print(f"Erro de configuração: {erro}")
        return
    except RespostaInvalidaError as erro:
        print(f"Resposta inadequada do modelo: {erro}")
        return

    exibir_resultado(resultado)

if __name__ == "__main__":
    main()