from functools import wraps
from flask import jsonify, request
from utils.conectar_db import PASTA_DATABASE

MODALIDADES = ["musculacao", "crossfit", "box", "jiu-jitsu", "muay-thai"]

# Middleware de verificar se o arquivo JSON existe
def verificar_arquivo(nome_arquivo):
    def decorador(funcao):
        @wraps(funcao)
        def wrapper(*args, **kwargs):
            caminho = PASTA_DATABASE / nome_arquivo
            if not caminho.is_file():
                return jsonify({"Erro": f"Arquivo {nome_arquivo} nao encontrado"}), 500
            return funcao(*args, **kwargs)
        return wrapper
    return decorador

# Middleware de verificar ID para buscar o objeto
def validar_id(funcao):
    @wraps(funcao)
    def wrapper(id, *args, **kwargs):
        if not id.isdigit():
            return jsonify({"Erro": "ID deve ser numerico"}), 400
        return funcao(int(id), *args, **kwargs)
    return wrapper

# Middleware para validar o criação de planos
def validar_planos(funcao):
    @wraps(funcao)
    def wrapper(*args, **kwargs):
        plano = request.get_json(silent=True) or {}
        if not isinstance(plano, dict):
            return jsonify({"Erro": "Corpo inválido. Use formato JSON"}), 400
        nome = plano.get("nome")
        preco = plano.get("preco")
        if not nome or not str(nome).strip():
            return jsonify({"Erro": "Nome nao informado"}), 400
        if not isinstance(preco, (int, float)) or preco <= 0:
            return jsonify({"Erro": "Preco deve ser um numero maior que zero"}), 400
        return funcao(*args, **kwargs)
    return wrapper

# Middleware para validar a idade minima permitida
def validar_idade_minima_modalidade(funcao):
    @wraps(funcao)
    def wrapper(*args, **kwargs):
        plano = request.get_json(silent=True) or {}
        if not isinstance(plano, dict):
            return jsonify({"Erro": "Corpo inválido. Use formato JSON"}), 400
        idade_minima = plano.get("idade_minima")
        modalidade = plano.get("modalidade")
        if not isinstance(idade_minima, int) or idade_minima < 15:
            return jsonify({"Erro": "Idade minima deve ser de 15 ou mais"}), 400
        if not isinstance(modalidade, str) or modalidade.lower() not in MODALIDADES:
            return jsonify({"Erro": F"Modalidade invalida. Use: {MODALIDADES}"}), 400
        return funcao(*args, **kwargs)
    return wrapper

# Middleware para validar cadastro de usuarios
def validar_usuarios(funcao):
    @wraps(funcao)
    def wrapper(*args, **kwargs):
        usuario = request.get_json(silent=True) or {}
        if not isinstance(usuario, dict):
            return jsonify({"Erro": "Corpo inválido. Use formato JSON"}), 400
        nome = usuario.get("nome")
        email = usuario.get("email")
        senha = usuario.get("senha")
        if not isinstance(nome, str) or not nome.strip():
            return jsonify({"Erro": "Nome nao informado"}), 400
        if not isinstance(email, str) or not email.strip():
            return jsonify({"Erro": "Email nao informado"}), 400
        antes, _, depois = email.strip().partition("@") # Estou separando em partes _ recebe o @, e antes e depois recebe oque vem antes e depois
        if not antes or not depois:
            return jsonify({"Erro": "Email invalido. Use: nome@dominio"}), 400
        if not isinstance(senha, str) or len(senha) < 6:
            return jsonify({"Erro": "Senha invalida, minimo de 6 caracteres"}), 400
        return funcao(*args, **kwargs)
    return wrapper

# Middleware para validar o login
def validar_login(funcao):
    @wraps(funcao)
    def wrapper(*args, **kwargs):
        login = request.get_json(silent=True) or {}
        if not isinstance(login, dict):
            return jsonify({"Erro": "Corpo inválido. Use formato JSON"}), 400
        email = login.get("email")
        senha = login.get("senha")
        if not isinstance(email, str) or not email.strip():
            return jsonify({"Erro": "Email nao informados"}), 400
        if not isinstance(senha, str) or not senha.strip():
            return jsonify({"Erro": "Senha nao informados"}), 400
        return funcao(*args, **kwargs)
    return wrapper