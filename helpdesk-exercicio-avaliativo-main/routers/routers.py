from flask import Blueprint
from controllers.chamado_controller import ChamadoController
from controllers.usuario_controller import UsuarioController

bp = Blueprint('helpdesk', __name__)

bp.add_url_rule('/usuarios', view_func=UsuarioController.listar_usuarios, methods=['GET'])
bp.add_url_rule('/usuarios/<int:id>', view_func=UsuarioController.detalhar_usuario, methods=['GET'])
bp.add_url_rule('/usuarios', view_func=UsuarioController.criar_usuario, methods=['POST'])
bp.add_url_rule('/usuarios/<int:id>', view_func=UsuarioController.atualizar_usuario, methods=['PUT'])
bp.add_url_rule('/usuarios/<int:id>', view_func=UsuarioController.excluir_usuario, methods=['DELETE'])
bp.add_url_rule('/usuarios/<int:id>/chamados', view_func=UsuarioController.listar_chamados_usuario, methods=['GET'])

bp.add_url_rule('/chamados', view_func=ChamadoController.listar_chamados, methods=['GET'])
bp.add_url_rule('/chamados/<int:id>', view_func=ChamadoController.detalhar_chamado, methods=['GET'])
bp.add_url_rule('/chamados', view_func=ChamadoController.criar_chamado, methods=['POST'])
bp.add_url_rule('/chamados/<int:id>', view_func=ChamadoController.atualizar_chamado, methods=['PUT'])
bp.add_url_rule('/chamados/<int:id>', view_func=ChamadoController.excluir_chamado, methods=['DELETE'])
bp.add_url_rule('/chamados/<int:id>/iniciar', view_func=ChamadoController.iniciar_chamado, methods=['PATCH'])
bp.add_url_rule('/chamados/<int:id>/atualizar', view_func=ChamadoController.atualizar_chamado, methods=['PATCH'])
bp.add_url_rule('/chamados/<int:id>/encerrar', view_func=ChamadoController.encerrar_chamado, methods=['PATCH'])
bp.add_url_rule('/chamados/abertos', view_func=ChamadoController.listar_chamados_abertos, methods=['GET'])
bp.add_url_rule('/chamados/prioridade/<string:prioridade>', view_func=ChamadoController.listar_chamados_por_prioridade, methods=['GET'])

bp.add_url_rule('/estatisticas', view_func=ChamadoController.listar_estatisticas, methods=['GET'])
