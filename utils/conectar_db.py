import json
from pathlib import Path

# Definindo os caminhos para os arquivos JSON
BASE_DIR = Path(__file__).resolve().parent.parent # Voltando para pasta raiz
PASTA_DATABASE = BASE_DIR / "database"

# Função para ler os dados do JSON de planos
def ler_dados(arquivo):
    '''Ler os dados do arquivo JSON passado pelo parametro. Pode ser mudado'''
    caminho = PASTA_DATABASE / arquivo
    with open(caminho, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

# Função para salvar dados no JSON de planos
def salvar_dados(dados: list, arquivo):
    '''Salva os dados no arquivo passados pelo parametro. Pode ser mudado'''
    caminho = PASTA_DATABASE / arquivo
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

# Função para criar o ID automaticamente
def proximo_id(dados: list):
    '''Retorna um número do proximo na lista passado pelo parametro'''
    return max((item["id"] for item in dados), default=0) + 1
