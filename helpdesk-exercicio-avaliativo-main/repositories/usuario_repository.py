from database import db
from models.usuario import Usuarios

class UsuarioRepository():
    @staticmethod
    def listar_usuarios():
        return Usuarios.query.all()

    @staticmethod
    def detalhar_usuario(id):
        return Usuarios.query.get(id)

    @staticmethod
    def criar_usuario(usuario):
        db.session.add(usuario)
        db.session.commit()

    @staticmethod
    def buscar_por_email(email):
        return Usuarios.query.filter_by(email=email).first()

    @staticmethod
    def atualizar_usuario(id, usuario_data):
        usuario = Usuarios.query.get(id)
        if usuario:
            for key, value in usuario_data.items():
                setattr(usuario, key, value)
            db.session.commit()

    @staticmethod
    def excluir_usuario(id):
        usuario = Usuarios.query.get(id)
        if usuario:
            db.session.delete(usuario)
            db.session.commit()

    @staticmethod
    def listar_chamados_usuario(id):
        return Usuarios.query.get(id).chamados

    @staticmethod
    def contar_todos_usuarios():
        return Usuarios.query.count()