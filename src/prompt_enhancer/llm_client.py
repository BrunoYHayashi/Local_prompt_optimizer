# imports gemini
from google import genai
from google.genai import types

#imports
from prompt_enhancer.config import obter_api_key, obter_modelo
from prompt_enhancer.system_prompt import SYSTEM_PROMPT

def enviar_para_llm(texto: str) -> str:
    client = genai.Client(api_key=obter_api_key())

    resposta = client.models.generate_content(
        model=obter_modelo(),
        contents=texto,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            response_mime_type="application/json",
        ),
    )

    return resposta.text