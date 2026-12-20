import os 

from dotenv import load_dotenv

load_dotenv()

class ConfigError(Exception):
    """Erro de configuração da aplicação."""

def obter_api_key() -> str:
    chave = os.getenv("GEMINI_API_KEY")
    if not chave:
        raise ConfigError(
            "A variável GEMINI_API_KEY não foi definida"
            "Crie um arquivo .env com base no .env.example"
        )
    return chave