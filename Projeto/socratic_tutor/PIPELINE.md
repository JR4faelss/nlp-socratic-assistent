# 🧠 Socratic Tutor — Pipeline de Desenvolvimento

## Visão Geral do Projeto

Um assistente de programação que **nunca entrega a resposta direta**.  
Em vez de corrigir o código do aluno, ele analisa o erro e gera **perguntas socráticas**
que guiam o aluno a descobrir a falha por conta própria.

**Linguagens suportadas:** Python e C.

---

## Arquitetura do Projeto

```
Projeto/
├── main.py                          # Ponto de entrada (CLI)
└── socratic_tutor/
    ├── PIPELINE.md                  # ← Você está aqui
    │
    ├── core/                        # Análise estática de código
    │   ├── parser_python.py         # AST + análise de erros Python
    │   └── parser_c.py              # Regex sobre saída do gcc
    │
    ├── nlp/                         # Camada de IA / LLM
    │   ├── prompt_templates.py      # System prompt socrático + templates
    │   └── llm_agent.py             # Orquestrador LangChain + chamada ao modelo
    │
    └── data/                        # Dataset para fine-tuning (Fase 2)
        └── samples.jsonl            # Pares (código+erro → pergunta socrática)
```

---

## Pipeline de Execução (Fluxo de Dados)

```
┌─────────────────────┐
│   INPUT DO ALUNO    │
│  código + erro/msg  │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  DETECÇÃO DE LINGUA │  main.py detecta se é .py ou .c
│    (Python ou C?)   │
└────────┬────────────┘
         │
    ┌────┴────┐
    ▼         ▼
┌────────┐ ┌────────┐
│ parser │ │ parser │   core/parser_python.py  →  usa `ast` + `traceback`
│ python │ │   c    │   core/parser_c.py       →  usa `regex` sobre output gcc
└───┬────┘ └───┬────┘
    └────┬─────┘
         │
         ▼
┌──────────────────────────┐
│   CONTEXTO ESTRUTURADO   │  dict com:
│  {                       │    - código_fonte
│    codigo, linha_erro,   │    - linha do erro
│    tipo_erro, mensagem,  │    - tipo (Syntax/Runtime/Logic)
│    trecho_relevante      │    - mensagem original
│  }                       │    - trecho isolado
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│   PROMPT SOCRÁTICO       │  nlp/prompt_templates.py
│                          │  Monta o system prompt + injeta o contexto
│  "Você é um tutor..."    │  estruturado dentro do template
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│   CHAMADA AO LLM         │  nlp/llm_agent.py
│                          │  LangChain → API do modelo
│  Fase 1: API (GPT/etc)  │  (ou modelo local no futuro)
│  Fase 2: Fine-tuned      │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│   OUTPUT: PERGUNTA       │
│   SOCRÁTICA              │  Apenas UMA pergunta que guia
│                          │  o aluno sem dar a resposta
└──────────────────────────┘
```

---

## Fases de Desenvolvimento

### Fase 1: MVP com Agentes (Zero-Shot / Few-Shot)

| Passo |          Arquivo          |                                                                O que fazer                                                                 |
| :---: | :-----------------------: | :----------------------------------------------------------------------------------------------------------------------------------------: | --- | ------------------------------------------------------------------------------- |
|  1.1  |  `core/parser_python.py`  | Implementar `analisar_codigo_python(codigo, erro)` usando `ast.parse()` para validar sintaxe e `traceback` para extrair linha/tipo do erro |
|  1.2  |    `core/parser_c.py`     |         Implementar `analisar_codigo_c(codigo, log_gcc)` usando regex para parsear a saída `arquivo.c:LINHA:COL: error: mensagem`          |
|  1.3  | `nlp/prompt_templates.py` |           Criar o **System Prompt Socrático** com regras estritas + `ChatPromptTemplate` do LangChain com slots para o contexto            |
|  1.4  |    `nlp/llm_agent.py`     |                                                           Montar a chain `prompt                                                           | llm | output_parser` usando LangChain, inicialmente com API externa (OpenAI/Groq/etc) |
|  1.5  |         `main.py`         |                          Integrar tudo: CLI que recebe arquivo + erro → parser → prompt → LLM → print da pergunta                          |
|  1.6  |        **Testar**         |                         Validar com 5-10 erros comuns (SyntaxError, NameError, segfault, etc.) e calibrar o prompt                         |

**Dependências (Fase 1):**

```
pip install langchain langchain-openai python-dotenv
```

**Variáveis de ambiente (.env):**

```
OPENAI_API_KEY=sk-...
# ou GROQ_API_KEY=gsk_...
```

---

### Fase 2: Fine-Tuning de Modelo Open-Source

| Passo | Arquivo              | O que fazer                                                                                      |
| :---: | -------------------- | ------------------------------------------------------------------------------------------------ |
|  2.1  | `data/samples.jsonl` | Construir dataset JSONL com 200+ pares `{instrução, resposta_socrática}`                         |
|  2.2  | Notebook externo     | Fine-tuning com LoRA/QLoRA sobre Llama 3 8B ou Mistral 7B usando `transformers` + `peft` + `trl` |
|  2.3  | `nlp/llm_agent.py`   | Trocar a chamada API pela inferência local com `transformers.pipeline` ou `llama.cpp`            |
|  2.4  | **Avaliar**          | Comparar qualidade das perguntas: modelo base vs. fine-tuned                                     |

**Formato do dataset (samples.jsonl):**

````json
{"instruction": "Código:\n```python\nfor i in range(10)\n    print(i)\n```\nErro: SyntaxError: expected ':'", "output": "Parece que o Python não entendeu onde a declaração do seu loop 'for' termina. O que costuma vir logo no final dessa linha antes de começarmos o bloco de indentação?"}
{"instruction": "Código:\n```c\nint main() {\n    int x;\n    printf(\"%d\", x);\n}\n```\nErro: warning: variable 'x' is uninitialized", "output": "Você declarou a variável 'x' com um tipo. Mas antes de usá-la no printf, o que você acha que ela contém neste momento? O que faltou fazer entre declarar e usar?"}
````

---

## Regras de Ouro do System Prompt

1. **NUNCA** fornecer código corrigido
2. **NUNCA** escrever trechos de código na resposta
3. Fazer **UMA** pergunta por vez
4. A pergunta deve apontar para a **região** do erro, não para a solução
5. Se o aluno insistir, reformular a pergunta de um ângulo diferente
6. Usar linguagem acessível e encorajadora

---

## Ordem de Implementação Recomendada

```
1. prompt_templates.py   ← Comece aqui (é o coração do projeto)
2. parser_python.py      ← Análise de erros Python com ast
3. parser_c.py           ← Regex sobre output do gcc
4. llm_agent.py          ← Conecta tudo ao LLM
5. main.py               ← CLI final
6. data/samples.jsonl    ← Dataset para Fase 2
```
