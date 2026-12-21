# imports gemini
# cria o cliente
from google import genai
# guarda as classes de configuração das chamadas
from google.genai import types

#imports
from prompt_enhancer.config import obter_api_key, obter_modelo
from prompt_enhancer.system_prompt import SYSTEM_PROMPT

def enviar_para_llm(texto: str) -> str:
    # cria o objeto que conversa com a API - caso de erro é ConfigError de config.py
    client = genai.Client(api_key=obter_api_key())

    # chamada com 3 argumentos
    resposta = client.models.generate_content(
        model=obter_modelo(), # modelo a usar
        contents=texto,  # prompt do usuário
        #configurações da chamada
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT, # regras do modelo
            response_mime_type="application/json", # pede à API que a resposta seja JSON
        ),
    )

    return resposta.text