from flask import jsonify, request
from services.chamado_service import ChamadoService

class ChamadoController():
    @staticmethod
    def listar_chamados():
        chamados = ChamadoService.listar_chamados()
        return jsonify([c.to_dict() for c in chamados]), 200

    @staticmethod
    def detalhar_chamado(id):
        chamado = ChamadoService.detalhar_chamado(id)
        if not chamado:
            return jsonify({"message": "Chamado não encontrado"}), 404
        return jsonify(chamado.to_dict()), 200

    @staticmethod
    def criar_chamado():
        dados = request.get_json(silent=True)
        if not dados:
            return jsonify({"message": "Dados inválidos"}), 400
        try:
            chamado = ChamadoService.criar_chamado(dados)
            return jsonify(chamado.to_dict()), 201
        except ValueError as e:
            return jsonify({"message": str(e)}), 400

    @staticmethod
    def atualizar_chamado(id):
        chamado = ChamadoService.detalhar_chamado(id)
        if not chamado:
            return jsonify({"message": "Chamado não encontrado"}), 404
        dados = request.get_json(silent=True)
        if not dados:
            return jsonify({"message": "Dados inválidos"}), 400
        try:
            ChamadoService.atualizar_chamado(id, dados)
            return jsonify({"message": "Chamado atualizado com sucesso"}), 200
        except ValueError as e:
            return jsonify({"message": str(e)}), 400

    @staticmethod
    def excluir_chamado(id):
        try:
            ChamadoService.excluir_chamado(id)
            return jsonify({"message": "Chamado excluído com sucesso"}), 200
        except ValueError as e:
            return jsonify({"message": str(e)}), 404

    @staticmethod
    def iniciar_chamado(id):
        try:
            ChamadoService.iniciar_chamado(id)
            return jsonify({"message": "Chamado iniciado com sucesso"}), 200
        except ValueError as e:
            return jsonify({"message": str(e)}), 400

    @staticmethod
    def encerrar_chamado(id):
        try:
            ChamadoService.encerrar_chamado(id)
            return jsonify({"message": "Chamado encerrado com sucesso"}), 200
        except ValueError as e:
            return jsonify({"message": str(e)}), 400

    @staticmethod
    def listar_chamados_abertos():
        chamados = ChamadoService.listar_chamados_abertos()
        return jsonify([c.to_dict() for c in chamados]), 200

    @staticmethod
    def listar_chamados_por_prioridade(prioridade):
        try:
            chamados = ChamadoService.listar_chamados_por_prioridade(prioridade)
            return jsonify([c.to_dict() for c in chamados]), 200
        except ValueError as e:
            return jsonify({"message": str(e)}), 400

    @staticmethod
    def listar_estatisticas():
        estatisticas = ChamadoService.listar_estatisticas()
        return jsonify(estatisticas), 200