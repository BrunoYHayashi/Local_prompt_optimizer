# Prompt Enhancer

Aplicação de terminal em Python que usa um modelo de linguagem (Google Gemini) para **analisar e aprimorar prompts**.

Você digita um texto que pretende enviar a uma IA. O programa devolve uma análise breve e uma versão mais clara e organizada desse texto. **O programa não executa a solicitação original**: ele melhora o prompt, não responde a ele.

## Princípios

1. **Aprimorar somente quando necessário.** Se o prompt já está adequado, ele é devolvido praticamente como está.
2. **Preservar a intenção original.** O modelo não inventa informações nem acrescenta requisitos que você não pediu.
3. **Respeitar partes protegidas.** Trechos que você pedir para não alterar são mantidos.
4. **Preservar código.** Código enviado junto com uma pergunta não é alterado nem analisado; só a pergunta ou instrução é melhorada.
5. **Nunca executar a tarefa.**
6. **Pedir esclarecimentos** quando a entrada é insuficiente para identificar uma intenção útil.

## Requisitos

- Python 3.10 ou superior (desenvolvido e testado com Python 3.14)
- Uma chave de API do Google Gemini, obtida no [Google AI Studio](https://aistudio.google.com)

## Instalação

### Windows (PowerShell)

```powershell
git clone <url-do-repositorio>
cd Local_prompt_optimizer

python -m venv .venv
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Se o PowerShell bloquear a ativação do ambiente virtual por política de execução de scripts, libere apenas para o seu usuário:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

### Linux e macOS (bash/zsh)

```bash
git clone <url-do-repositorio>
cd Local_prompt_optimizer

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

Em algumas distribuições Debian/Ubuntu, o módulo `venv` vem em um pacote separado. Se `python3 -m venv` falhar, instale-o:

```bash
sudo apt install python3-venv
```

Com o ambiente ativado, o prompt do terminal passa a mostrar `(.venv)` no começo da linha.

## Configuração

Crie o arquivo `.env` a partir do modelo:

```powershell
# Windows (PowerShell)
Copy-Item .env.example .env
```

```bash
# Linux e macOS
cp .env.example .env
```

Edite o `.env` e preencha:

```
GEMINI_API_KEY=sua_chave_aqui
GEMINI_MODEL=gemini-3.5-flash-lite
```

| Variável | Obrigatória | Descrição |
|---|---|---|
| `GEMINI_API_KEY` | Sim | Chave da API do Gemini |
| `GEMINI_MODEL` | Não | Modelo a usar. Padrão: `gemini-3.5-flash-lite` |

O arquivo `.env` está no `.gitignore` e **nunca deve ser enviado ao GitHub**.

## Como executar

Na raiz do projeto, com o ambiente virtual ativado:

```powershell
# Windows (PowerShell)
$env:PYTHONPATH = "src"
python -m prompt_enhancer.main
```

```bash
# Linux e macOS
PYTHONPATH=src python -m prompt_enhancer.main
```

A variável `PYTHONPATH` faz o Python encontrar o pacote dentro de `src/`. No PowerShell, ela vale apenas para a janela atual do terminal. No Linux/macOS, a forma acima a define só para aquele comando; se preferir defini-la para toda a sessão do terminal, use `export PYTHONPATH=src`.

Dentro do ambiente virtual ativado no Linux/macOS, o comando `python` aponta para o Python do ambiente. Se ele não existir no seu sistema fora do ambiente virtual, use `python3`.

## Exemplos

**Prompt que precisa de melhoria**

```
Digite seu prompt: explica git pra mim q sou iniciante e quero usar em projeto da faculdade

Análise: O texto original continha gírias e abreviações. O prompt foi aprimorado para tornar a instrução mais clara e organizada, mantendo exatamente a mesma intenção e contexto do usuário.

Prompt final:
Explique o Git para um iniciante que pretende usá-lo em um projeto da faculdade.
```

**Entrada insuficiente**

```
Digite seu prompt: Crie um programa para mim

Análise: O texto fornecido é muito genérico e não especifica qual programa deve ser criado.

Preciso de mais informações:
- Qual é a linguagem de programação ou tecnologia que você deseja usar?
- Qual é o objetivo principal do programa e quais funcionalidades ele deve ter?
```

**Prompt já adequado**

Para `Me explique cache em arquitetura de computadores.`, o modelo devolve o status `unchanged` e mantém o texto como está.

**Entrada vazia**

```
Digite seu prompt:
Entrada vazia. Digite um texto para aprimorar
```

## Formato da resposta do modelo

Internamente, o modelo responde em JSON com quatro campos:

| Campo | Descrição |
|---|---|
| `status` | `unchanged`, `improved` ou `needs_clarification` |
| `analysis` | Análise breve do que foi identificado ou melhorado |
| `improved_prompt` | Prompt final (vazio quando `needs_clarification`) |
| `questions` | Perguntas ao usuário (só preenchido quando `needs_clarification`) |

A resposta é validada antes de ser exibida: JSON inválido, campos ausentes ou status desconhecido geram uma mensagem de erro clara.

## Tratamento de erros

| Situação | Comportamento |
|---|---|
| Entrada vazia | Mensagem amigável, sem chamar a API |
| `GEMINI_API_KEY` ausente | Mensagem indicando como criar o `.env` |
| Resposta do modelo inválida | Mensagem de erro, sem exibir dados inconsistentes |

## Estrutura do projeto

```
Local_prompt_optimizer/
├── src/
│   └── prompt_enhancer/
│       ├── __init__.py
│       ├── main.py              # entrada, saída e tratamento de erros
│       ├── config.py            # leitura de configurações do .env
│       ├── prompt_processor.py  # leitura e validação da resposta
│       ├── llm_client.py        # comunicação com a API Gemini
│       └── system_prompt.py     # instruções enviadas ao modelo
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Provedor e modelo de linguagem

- **Provedor:** Google Gemini API (biblioteca `google-genai`)
- **Modelo padrão:** `gemini-3.5-flash-lite` (configurável pelo `.env`)

## Privacidade

No plano gratuito da Gemini API, os dados enviados podem ser usados pelo Google para melhorar seus produtos. **Não envie dados sensíveis, senhas ou código proprietário** ao usar o programa com uma chave do plano gratuito.

## Dependências

As versões exatas estão em `requirements.txt`. As principais são `google-genai` (cliente da API) e `python-dotenv` (leitura do `.env`).

## Status do projeto

- [x] Fluxo principal de aprimoramento
- [x] Credenciais fora do código
- [x] Separação em módulos
- [x] Validação de entrada e da resposta do modelo
- [x] Erros de configuração
- [ ] Erros de comunicação e timeout
- [ ] Testes automatizados (sem chamadas reais à API)
- [ ] Logs seguros
- [ ] Esclarecimento interativo (perguntar e refinar o prompt)

## Limitações conhecidas

- A entrada é lida em uma única linha, então código com várias linhas ainda não pode ser colado diretamente.
- O modelo pode variar a resposta entre execuções do mesmo texto.
