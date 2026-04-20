'''
Orquestrador do LangChain / Chamada do Modelo
'''

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from socratic_tutor.nlp.prompt_templates import construir_prompt_socratico

load_dotenv()

# Dicionário em memória para guardar o histórico da conversa (pode ser substituído por banco depois)
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

def get_socratic_chain():
    """
    Inicializa a Chain do Tutor Socrático.
    """
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2) # Temperatura baixa para focar no erro
    
    # 1. Pega o prompt com placeholders de memória
    prompt = construir_prompt_socratico()
    
    # 2. Conversor para o formato de texto final
    output_parser = StrOutputParser()

    # 3. Monta a Chain base no padrão LCEL
    chain = prompt | llm | output_parser
    
    # 4. Adiciona o gerenciador de histórico do LangChain
    chain_with_memory = RunnableWithMessageHistory(
        chain,
        get_session_history,
        input_messages_key="entrada_aluno", # Salva a conversa do aluno no histórico
        history_messages_key="chat_history"
    )

    return chain_with_memory

# Teste rápido do MVP
if __name__ == "__main__":
    tutor_chain = get_socratic_chain()
    
    # ID fixo para a sessão interativa do teste
    config = {"configurable": {"session_id": "teste-socratico-01"}}
    
    print("🤖 Tutor Socrático Iniciado. Cole seu código e o erro (ou digite 'sair'):")
    while True:
        user_input = input("\nAluno: ")
        if user_input.lower() in ['sair', 'exit', 'quit']:
            break
            
        # O ".invoke" agora retorna diretamente a string por causa do StrOutputParser
        response = tutor_chain.invoke(
            {
                "codigo": user_input,
                "tipo_erro": "Erro Desconhecido",
                "mensagem": "Nenhuma",
                "linha_erro": "1",
                "trecho_relevante": user_input
            },
            config=config # Passa o ID da sessão para a memória puxar
        )
        print(f"\nTutor: {response}")