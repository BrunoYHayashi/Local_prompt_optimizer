# Modulo para interagir com o SO
import os 

# python dotenv
from dotenv import load_dotenv

# Procura .env e copia cada linha para as variáveis ambiente do programa
load_dotenv()

# Cria tipo de erro que herda de Exception
class ConfigError(Exception):
    """Erro de configuração da aplicação."""


def obter_api_key() -> str:
    # Lê a variável ambiente
    chave = os.getenv("GEMINI_API_KEY")

    # None ou string vazia
    if not chave:
        raise ConfigError(
            "A variável GEMINI_API_KEY não foi definida"
            "Crie um arquivo .env com base no .env.example"
        )
    
    return chave