from prompt_enhancer.llm_client import enviar_para_llm

def aprimorar_prompt(texto: str) -> str:
        return enviar_para_llm(texto)