from flask import jsonify, request
from services.usuario_service import UsuarioService

class UsuarioController():
    @staticmethod
    def validar_request(dados):
        if not dados:
            return jsonify({"message": "Dados inválidos"}), 400
        if "nome" not in dados or "email" not in dados or "setor" not in dados:
            return jsonify({"message": "Campos obrigatórios ausentes"}), 400
        return None

    @staticmethod
    def listar_usuarios():
        usuarios = UsuarioService.listar_usuarios()
        return jsonify([u.to_dict() for u in usuarios]), 200

    @staticmethod
    def detalhar_usuario(id):
        usuario = UsuarioService.detalhar_usuario(id)
        if not usuario:
            return jsonify({"message": "Usuário não encontrado"}), 404
        return jsonify(usuario.to_dict()), 200

    @staticmethod
    def criar_usuario():
        dados = request.get_json(silent=True)
        erro = UsuarioController.validar_request(dados)
        if erro:
            return erro
        try:
            usuario = UsuarioService.criar_usuario(dados)
            return jsonify(usuario.to_dict()), 201
        except ValueError as e:
            return jsonify({"message": str(e)}), 400

    @staticmethod
    def atualizar_usuario(id):
        usuario = UsuarioService.detalhar_usuario(id)
        if not usuario:
            return jsonify({"message": "Usuário não encontrado"}), 404
        dados = request.get_json(silent=True)
        if not dados:
            return jsonify({"message": "Dados inválidos"}), 400
        try:
            UsuarioService.atualizar_usuario(id, dados)
            return jsonify({"message": "Usuário atualizado com sucesso"}), 200
        except ValueError as e:
            return jsonify({"message": str(e)}), 400

    @staticmethod
    def excluir_usuario(id):
        try:
            UsuarioService.excluir_usuario(id)
            return jsonify({"message": "Usuário excluído com sucesso"}), 200
        except ValueError as e:
            msg = str(e)
            if "não encontrado" in msg:
                return jsonify({"message": msg}), 404
            return jsonify({"message": msg}), 400

    @staticmethod
    def listar_chamados_usuario(id):
        chamados = UsuarioService.listar_chamados_usuario(id)
        if chamados is None:
            return jsonify({"message": "Usuário não encontrado"}), 404
        return jsonify([c.to_dict() for c in chamados]), 200