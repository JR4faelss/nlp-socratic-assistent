'''
Lógica para ler logs do compilador C
'''

import re


def analisar_codigo_c(codigo, log_gcc):
    """
    Analisa a saída do gcc/clang e extrai informações do erro.
    Formato esperado: arquivo.c:LINHA:COL: error|warning: mensagem
    """
    # Regex para capturar linha, coluna, tipo e mensagem
    padrao = r':(\d+):(\d+):\s*(error|warning):\s*(.*)'
    match = re.search(padrao, log_gcc)

    if match:
        linha = int(match.group(1))
        tipo_erro = match.group(3).capitalize()  # "Error" ou "Warning"
        mensagem = match.group(4).strip()

        # Trecho relevante com proteção contra índice fora do range
        linhas = codigo.splitlines()
        trecho = linhas[linha - 1] if linha <= len(linhas) else None

        return {
            "codigo": codigo,
            "erro": log_gcc,
            "tipo_erro": tipo_erro,
            "mensagem": mensagem,
            "linha_erro": linha,
            "trecho_relevante": trecho
        }

    return {
        "codigo": codigo,
        "erro": log_gcc,
        "tipo_erro": "Desconhecido",
        "mensagem": "Não foi possível analisar o erro",
        "linha_erro": None,
        "trecho_relevante": None
    }