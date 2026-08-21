from repositories.usuario_repository import UsuarioRepository
from models.usuario import Usuarios

class UsuarioService():
    @staticmethod
    def listar_usuarios():
        return UsuarioRepository.listar_usuarios()

    @staticmethod
    def detalhar_usuario(id):
        return UsuarioRepository.detalhar_usuario(id)

    @staticmethod
    def criar_usuario(dados):
        if UsuarioRepository.buscar_por_email(dados.get("email")):
            raise ValueError("E-mail já cadastrado")
        usuario = Usuarios(
            nome=dados.get("nome"),
            email=dados.get("email"),
            setor=dados.get("setor")
        )
        UsuarioRepository.criar_usuario(usuario)
        return usuario

    @staticmethod
    def atualizar_usuario(id, dados):
        if "email" in dados:
            existente = UsuarioRepository.buscar_por_email(dados["email"])
            if existente and existente.id != id:
                raise ValueError("E-mail já cadastrado por outro usuário")
        return UsuarioRepository.atualizar_usuario(id, dados)

    @staticmethod
    def excluir_usuario(id):
        usuario = UsuarioRepository.detalhar_usuario(id)
        if not usuario:
            raise ValueError("Usuário não encontrado")
        if len(usuario.chamados) > 0:
            raise ValueError("Não é permitido excluir um usuário que possui chamados cadastrados")
        return UsuarioRepository.excluir_usuario(id)

    @staticmethod
    def listar_chamados_usuario(id):
        usuario = UsuarioRepository.detalhar_usuario(id)
        if not usuario:
            return None
        return UsuarioRepository.listar_chamados_usuario(id)