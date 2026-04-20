'''
Lógica para ler e analisar código Python com ast
'''

import ast
import re


def analisar_codigo_python(codigo, erro=None):
    """
    Analisa código Python e extrai informações sobre o erro.
    
    Caminho 1: ast.parse falha → SyntaxError (capturado no except)
    Caminho 2: ast.parse funciona → código é válido sintaticamente,
               então o erro é de runtime (NameError, TypeError, etc.)
               e precisa ser extraído do traceback que o aluno colou.
    """
    # ── Caminho 1: Tenta compilar com ast ──────────────────────────
    try:
        ast.parse(codigo)
    except SyntaxError as e:
        # ast.parse falhou → é um erro de SINTAXE
        linhas = codigo.splitlines()
        trecho = linhas[e.lineno - 1] if e.lineno and e.lineno <= len(linhas) else None
        return {
            "codigo": codigo,
            "erro": erro,
            "tipo_erro": "SyntaxError",
            "mensagem": e.msg,
            "linha_erro": e.lineno,
            "trecho_relevante": trecho
        }

    # ── Caminho 2: Compilou OK → erro é de RUNTIME ────────────────
    # Se o aluno colou um traceback, extraímos com regex
    if erro:
        return _parsear_traceback(codigo, erro)

    # Nenhum erro encontrado
    return {
        "codigo": codigo,
        "erro": None,
        "tipo_erro": None,
        "mensagem": "Código sintaticamente válido. Nenhum erro reportado.",
        "linha_erro": None,
        "trecho_relevante": None
    }


def _parsear_traceback(codigo, texto_traceback):
    """
    Extrai tipo, mensagem e linha de um traceback Python colado pelo aluno.
    
    Exemplos de padrões capturados:
        File "script.py", line 5, in <module>
        NameError: name 'x' is not defined
    """
    linha_erro = None
    tipo_erro = "RuntimeError"
    mensagem = texto_traceback.strip()

    # Captura a linha: File "xxx", line 42
    match_linha = re.search(r'line (\d+)', texto_traceback)
    if match_linha:
        linha_erro = int(match_linha.group(1))

    # Captura tipo e mensagem: NameError: name 'x' is not defined
    match_erro = re.search(r'(\w+Error):\s*(.+)', texto_traceback)
    if match_erro:
        tipo_erro = match_erro.group(1)
        mensagem = match_erro.group(2).strip()

    # Extrai o trecho relevante do código
    linhas = codigo.splitlines()
    trecho = linhas[linha_erro - 1] if linha_erro and linha_erro <= len(linhas) else None

    return {
        "codigo": codigo,
        "erro": texto_traceback,
        "tipo_erro": tipo_erro,
        "mensagem": mensagem,
        "linha_erro": linha_erro,
        "trecho_relevante": trecho
    }
