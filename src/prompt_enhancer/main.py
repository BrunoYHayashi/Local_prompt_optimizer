from prompt_enhancer.prompt_processor import aprimorar_prompt

def main():
    texto = input("Digite seu prompt: ")
    resultado = aprimorar_prompt(texto)
    print(resultado)

if __name__ == "__main__":
    main()