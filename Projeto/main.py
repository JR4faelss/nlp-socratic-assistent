'''NLP com Deep Learning: 
Um assistente de NLP treinado para adotar o "Método Socrático". 
Em vez de corrigir o código C ou Python do aluno, o modelo analisa a sintaxe e o erro,
e então gera perguntas em linguagem natural para guiar o aluno a descobrir o erro por conta própria.

USO (CLI):
    python main.py --lang python --arquivo codigo.py
    python main.py --lang python --codigo "for i in range(10)\n    print(i)"
    python main.py --lang c --arquivo main.c --log "main.c:10:5: error: expected ';'"
    python main.py --lang python --arquivo codigo.py --erro "NameError: name 'x' is not defined"
    python main.py --interativo
'''

import argparse
import sys
import os

# Adiciona a pasta Projeto/ ao path para os imports funcionarem
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from socratic_tutor.core.parser_python import analisar_codigo_python
from socratic_tutor.core.parser_c import analisar_codigo_c
from socratic_tutor.nlp.llm_agent import get_socratic_chain


def ler_arquivo(caminho: str) -> str:
    """Lê o conteúdo de um arquivo de código."""
    try:
        with open(caminho, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"❌ Arquivo não encontrado: {caminho}")
        sys.exit(1)


def exibir_contexto(contexto: dict):
    """Exibe o contexto extraído pelos parsers de forma organizada."""
    print(f"\n{'='*50}")
    print(f"📋 CONTEXTO EXTRAÍDO")
    print(f"{'='*50}")
    print(f"  Tipo do Erro:  {contexto.get('tipo_erro', '?')}")
    print(f"  Mensagem:      {contexto.get('mensagem', '?')}")
    print(f"  Linha:         {contexto.get('linha_erro', '?')}")
    
    trecho = contexto.get('trecho_relevante')
    if trecho:
        print(f"  Trecho:        {trecho}")
    print(f"{'='*50}")


def modo_interativo(chain, contexto: dict, config: dict):
    """Loop de conversa multi-turno com o tutor socrático."""
    print(f"\n{'='*50}")
    print("🎓 TUTOR SOCRÁTICO — Modo Interativo")
    print("   Digite 'sair' para encerrar")
    print(f"{'='*50}")

    # Primeira pergunta baseada no contexto
    contexto["entrada_aluno"] = "Oi, o compilador apontou o erro acima no meu código. O que eu deveria olhar primeiro?"
    resposta = chain.invoke(contexto, config=config)
    print(f"\n🤔 Tutor: {resposta}")

    while True:
        entrada = input("\n📝 Aluno: ").strip()
        if entrada.lower() in ('sair', 'exit', 'quit'):
            print("\n✅ Boa sorte nos estudos! 🚀")
            break

        # Atualiza a mensagem da rodada SOMENTE no "entrada_aluno", preservando o "codigo" intacto
        contexto["entrada_aluno"] = entrada
        resposta = chain.invoke(contexto, config=config)
        print(f"\n🤔 Tutor: {resposta}")


def main():
    parser = argparse.ArgumentParser(
        description="🎓 Tutor Socrático — Aprenda a debugar com perguntas, não respostas.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
        Exemplos de uso:
            python main.py --lang python --arquivo codigo.py
            python main.py --lang python --codigo "for i in range(10)\\n    print(i)"
            python main.py --lang c --arquivo main.c --log "main.c:10:5: error: expected ';'"
            python main.py --interativo
        """
    )

    parser.add_argument('--lang', choices=['python', 'c'], required=True,
                        help='Linguagem do código (python ou c)')
    parser.add_argument('--arquivo', type=str, default=None,
                        help='Caminho para o arquivo de código do aluno')
    parser.add_argument('--codigo', type=str, default=None,
                        help='Código do aluno como string (alternativa a --arquivo)')
    parser.add_argument('--erro', type=str, default=None,
                        help='Mensagem de erro / traceback (para Python)')
    parser.add_argument('--log', type=str, default=None,
                        help='Log do compilador gcc (para C)')
    parser.add_argument('--interativo', action='store_true',
                        help='Ativa o modo interativo (multi-turno com memória)')

    args = parser.parse_args()

    # ── 1. Lê o código ─────────────────────────────────────────────
    if args.arquivo:
        codigo = ler_arquivo(args.arquivo)
    elif args.codigo:
        codigo = args.codigo.replace('\\n', '\n')
    else:
        print("❌ Forneça --arquivo ou --codigo")
        sys.exit(1)

    # ── 2. Analisa com o parser correspondente ─────────────────────
    print("\n🔍 Analisando o código...")

    if args.lang == 'python':
        contexto = analisar_codigo_python(codigo, args.erro)
    elif args.lang == 'c':
        if not args.log:
            print("⚠️  Para código C, forneça o log do compilador com --log")
            sys.exit(1)
        contexto = analisar_codigo_c(codigo, args.log)

    # ── 3. Exibe o que o parser encontrou ──────────────────────────
    exibir_contexto(contexto)

    # Verifica se há erro para analisar
    if contexto.get('tipo_erro') is None:
        print("\n✅ Nenhum erro detectado no código!")
        return

    # ── 4. Monta o dicionário para a chain ─────────────────────────
    entrada_chain = {
        "codigo":           contexto["codigo"],
        "tipo_erro":        contexto.get("tipo_erro", "Desconhecido"),
        "mensagem":         contexto.get("mensagem", ""),
        "linha_erro":       str(contexto.get("linha_erro", "?")),
        "trecho_relevante": contexto.get("trecho_relevante", ""),
        "entrada_aluno":    "Poderia me fazer uma pergunta simples e rápida para me guiar a descobrir esse erro?"
    }

    # ── 5. Inicializa a chain e chama o LLM ────────────────────────
    print("\n🧠 Consultando o tutor socrático...\n")
    chain = get_socratic_chain()
    config = {"configurable": {"session_id": "cli-session"}}

    if args.interativo:
        modo_interativo(chain, entrada_chain, config)
    else:
        resposta = chain.invoke(entrada_chain, config=config)
        print(f"🤔 Tutor: {resposta}\n")


if __name__ == "__main__":
    main()