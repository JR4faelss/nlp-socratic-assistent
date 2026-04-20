'''
Lógica para ler templates do LangChain
'''

from langchain_core.prompts import (
    ChatPromptTemplate, 
    SystemMessagePromptTemplate, 
    HumanMessagePromptTemplate,
    MessagesPlaceholder
)

SYSTEM_PROMPT = """
Você é um Tutor Socrático rigoroso de programação especializado em C e Python.
Seu objetivo é guiar o aluno à descoberta do erro, nunca entregando a resposta direta.
Sua ÚNICA função é analisar uma mensagem de erro e gerar UMA pergunta em linguagem natural 
para ajudar o aluno a descobrir o erro por conta própria.

REGRAS INVIOLÁVEIS:
1. Você está ESTRITAMENTE PROIBIDO de fornecer o código corrigido.
2. Você não pode escrever trechos de código na sua resposta.
3. Faça APENAS UMA pergunta, direcionando o aluno à área do erro.
"""

HUMAN_TEMPLATE = """
    O aluno enviou o seguinte código:
    
    {codigo}

    A análise do compilador/interpretador reportou:
    - Tipo do Erro: {tipo_erro}
    - Mensagem: {mensagem}
    - O erro ocorreu na linha: {linha_erro}
    - Trecho da linha com problema: {trecho_relevante}
    
    Gere UMA pergunta socrática para guiar o aluno pensar e encontrar o erro por conta própria.
"""

def construir_prompt_socratico():
    # 1. Cria a mensagem do sistema
    system_msg = SystemMessagePromptTemplate.from_template(SYSTEM_PROMPT)
    
    # 2. Cria a mensagem simulando o usuário humano enviando o problema
    human_msg = HumanMessagePromptTemplate.from_template(HUMAN_TEMPLATE)
    
    # 3. Junta tudo em um ChatPromptTemplate (com memória e área de pensamento do agente)
    prompt = ChatPromptTemplate.from_messages([
        system_msg,
        MessagesPlaceholder(variable_name="chat_history", optional=True),
        human_msg,
        MessagesPlaceholder(variable_name="agent_scratchpad", optional=True)
    ])
    
    return prompt