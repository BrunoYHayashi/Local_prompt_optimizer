import json

from prompt_enhancer.llm_client import enviar_para_llm

STATUS_VALIDOS = {"unchanged", "improved", "needs_clarification"}
CAMPOS_OBRIGATORIOS = ("status", "analysis", "improved_prompt", "questions")

class RespostaInvalidaError(Exception):
       """A resposta do modelo não está no formato esperado."""

def aprimorar_prompt(texto) -> dict:
        resposta_bruta = enviar_para_llm(texto)

        try:
                # Converte string em json
                dados = json.loads(resposta_bruta)
        except (json.JSONDecodeError, TypeError) as erro:
                raise RespostaInvalidaError(
                "A resposta do modelo não é um JSON válido"
                ) from erro
        # _ é uma convenção significa "função de uso interno deste módulo"
        _validar(dados)
        return dados


def _validar(dados) -> None:
        # confere se JSON é um objeto e não uma lista ou número
        if not isinstance(dados, dict):
                raise RespostaInvalidaError("A resposta do modelo não é um objeto JSON")

        # confere se os quatro campos existem
        for campo in CAMPOS_OBRIGATORIOS:
                if campo not in dados:
                        raise RespostaInvalidaError(f"Campo ausente na resposta: {campo}")
        
        # confere o status é um dos três valores permitidos
        if dados["status"] not in STATUS_VALIDOS:
                raise RespostaInvalidaError(f"Status inesperado: {dados['status']}")
        
        # confere se questions é uma lista
        if not isinstance(dados["questions"], list):
                raise RespostaInvalidaError("O campo 'questions' deve ser uma lista")