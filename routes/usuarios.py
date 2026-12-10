from flask import Blueprint, jsonify, request
from utils.conectar_db import *

# Criando Blueprint para as rotas de planos
usuarios_rotas = Blueprint("usuarios", __name__)

# Rota de Cadastro de usuarios
@usuarios_rotas.route("/usuarios", methods=["POST"])
def cadastrar_usuario():
    dado = request.get_json(silent=True)
    usuarios = ler_dados(arquivo="usuarios.json")
    for usuario in usuarios:
        if usuario["email"] == dado["email"]:
            return jsonify({"Erro": "Email ja existente"}), 409
    usuarios.append(dado)
    salvar_dados(usuarios, arquivo="usuarios.json")
    return jsonify({"Mensagem": "Usuario cadastrado com sucesso"}), 201

@usuarios_rotas.route("/login", methods=["POST"])
def fazer_login():
    login = request.get_json(silent=True)
    usuarios = ler_dados(arquivo="usuarios.json")
    for usuario in usuarios:
        if usuario["email"] == login["email"] and usuario["senha"] == login["senha"]:
            return jsonify({"Messagem": "Login realizado com sucesso", "Conta": f"{usuario["nome"]}"}), 200
    return jsonify({"Erro": "Credenciais incorretas"}), 401