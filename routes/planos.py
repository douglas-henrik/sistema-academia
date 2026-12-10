from flask import Blueprint, jsonify, request
from utils.conectar_db import *

# Criando Blueprint para as rotas de planos
planos_rotas = Blueprint("planos", __name__)

# Rota de Listagem dos planos
@planos_rotas.route("/planos", methods=["GET"])
def listar_planos():
    planos = ler_dados(arquivo="planos.json")
    return jsonify(planos), 200

# Rota de Buscar plano por ID
@planos_rotas.route("/planos/<int:id>", methods=["GET"])
def buscar_planos_id(id):
    planos = ler_dados(arquivo="planos.json")
    for plano in planos:
        if plano["id"] == id:
            return jsonify(plano), 200
    return jsonify({"Erro": "Plano nao encontrado"}), 404

# Rota de Cadastro de planos
@planos_rotas.route("/planos", methods=["POST"])
def cadastrar_plano():
    dado = request.get_json(silent=True)
    planos = ler_dados(arquivo="planos.json")
    planos.append(
        {
            "id": proximo_id(planos),
            "nome": dado["nome"],
            "preco": dado["preco"],
        }
    )
    salvar_dados(planos, arquivo="planos.json")
    return jsonify({"Mensagem": "Plano criado com sucesso"}), 201

# Rota de Edição de planos
@planos_rotas.route("/planos/<int:id>", methods=["PUT"])
def editar_plano(id):
    novo_dado = request.get_json(silent=True)
    planos = ler_dados(arquivo="planos.json")
    for plano in planos:
        if plano["id"] == id:
            plano["nome"] = novo_dado["nome"]
            plano["preco"] = novo_dado["preco"]
            salvar_dados(planos, arquivo="planos.json")
            return jsonify({"Mensagem": "Plano editado com sucesso"}), 200
    return jsonify({"Erro": "Plano nao encontrado"}), 404

# Rota para Excluir plano
@planos_rotas.route("/planos/<int:id>", methods=["DELETE"])
def excluir_plano(id):
    planos = ler_dados(arquivo="planos.json")
    for plano in planos:
        if plano["id"] == id:
            planos.remove(plano)
            salvar_dados(planos, arquivo="planos.json")
            return jsonify({"Mensagem": "Plano excluido com sucesso"}), 200
    return jsonify({"Erro": "Plano nao encontrado"}), 404