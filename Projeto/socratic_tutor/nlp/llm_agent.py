'''
Orquestrador do LangChain / Chamada do Modelo
'''

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain.memory import ConversationBufferMemory
from prompt_templates import construir_prompt_socratico

load_dotenv()

# Aqui entrariam as ferramentas caso o agente precise compilar o código ou buscar documentação
# from tutor_tools import evaluate_syntax_tool 
tools = [] 

def get_socratic_agent():
    """
    Inicializa o agente de NLP treinado para o Método Socrático.
    """
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2) # Temperatura baixa para focar no erro

    # Usa a função do seu arquivo de prompts em vez de reconstruir do zero!
    prompt = construir_prompt_socratico()

    # Inicializa a memória da mesma forma que você fez na clínica
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )

    agent = create_tool_calling_agent(llm, tools, prompt)
    
    agent_executor = AgentExecutor(
        agent=agent, 
        tools=tools, 
        memory=memory,
        verbose=True
    )

    return agent_executor

# Teste rápido do MVP
if __name__ == "__main__":
    tutor = get_socratic_agent()
    
    print("🤖 Tutor Socrático Iniciado. Cole seu código e o erro (ou digite 'sair'):")
    while True:
        user_input = input("\nAluno: ")
        if user_input.lower() in ['sair', 'exit', 'quit']:
            break
            
        response = tutor.invoke({
            "codigo": user_input,
            "tipo_erro": "Erro Desconhecido",
            "mensagem": "Nenhuma",
            "linha_erro": "1",
            "trecho_relevante": user_input
        })
        print(f"\nTutor: {response['output']}")