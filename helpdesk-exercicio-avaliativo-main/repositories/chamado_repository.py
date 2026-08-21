from database import db
from models.chamado import Chamados

class ChamadoRepository():
    @staticmethod
    def listar_chamados():
        return Chamados.query.all()

    @staticmethod
    def detalhar_chamado(id):
        return Chamados.query.get(id)

    @staticmethod
    def criar_chamado(chamado):
        db.session.add(chamado)
        db.session.commit()
        return chamado

    @staticmethod
    def atualizar_chamado(id, chamado_data):
        chamado = Chamados.query.get(id)
        if chamado:
            for key, value in chamado_data.items():
                setattr(chamado, key, value)
            db.session.commit()
        return chamado

    @staticmethod
    def excluir_chamado(id):
        chamado = Chamados.query.get(id)
        if chamado:
            db.session.delete(chamado)
            db.session.commit()

    @staticmethod
    def listar_chamados_abertos():
        return Chamados.query.filter_by(status='Aberto').all()

    @staticmethod
    def listar_chamados_por_prioridade(prioridade):
        return Chamados.query.filter_by(prioridade=prioridade).all()

    @staticmethod
    def contar_todos_chamados():
        return Chamados.query.count()

    @staticmethod
    def contar_chamados_por_status(status):
        return Chamados.query.filter_by(status=status).count()