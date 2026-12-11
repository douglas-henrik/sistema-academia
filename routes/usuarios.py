from flask import Blueprint, jsonify, request
from utils.conectar_db import *
from middlewares.validacoes import *

# Criando Blueprint para as rotas de planos
usuarios_rotas = Blueprint("usuarios", __name__)

# Rota de Cadastro de usuarios
@usuarios_rotas.route("/usuarios", methods=["POST"])
@verificar_arquivo("usuarios.json")
@validar_usuarios
def cadastrar_usuario():
    dado = request.get_json(silent=True) or {}
    usuarios = ler_dados(arquivo="usuarios.json")
    for usuario in usuarios:
        if usuario["email"] == dado["email"]:
            return jsonify({"Erro": "Email ja existente"}), 409
    novo = {"nome": dado["nome"].strip(), "email": dado["email"].strip(), "senha": dado["senha"]}
    usuarios.append(novo)
    salvar_dados(usuarios, arquivo="usuarios.json")
    return jsonify({"Mensagem": "Usuario cadastrado com sucesso"}), 201

@usuarios_rotas.route("/login", methods=["POST"])
@verificar_arquivo("usuarios.json")
@validar_login
def fazer_login():
    login = request.get_json(silent=True) or {}
    usuarios = ler_dados(arquivo="usuarios.json")
    for usuario in usuarios:
        if usuario["email"] == login["email"] and usuario["senha"] == login["senha"]:
            return jsonify({"Mensagem": "Login realizado com sucesso", "Conta": f"{usuario['nome']}"}), 200
    return jsonify({"Erro": "Credenciais incorretas"}), 401