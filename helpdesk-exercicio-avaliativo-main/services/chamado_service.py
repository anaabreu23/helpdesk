from datetime import datetime
from repositories.chamado_repository import ChamadoRepository
from repositories.usuario_repository import UsuarioRepository
from models.chamado import Chamados

class ChamadoService():
    @staticmethod
    def listar_chamados():
        return ChamadoRepository.listar_chamados()

    @staticmethod
    def detalhar_chamado(id):
        return ChamadoRepository.detalhar_chamado(id)

    @staticmethod
    def criar_chamado(dados):
        titulo = dados.get("titulo")
        descricao = dados.get("descricao")
        prioridade = dados.get("prioridade")
        usuario_id = dados.get("usuario_id")

        if not titulo:
            raise ValueError("Título é obrigatório")
        if len(titulo) < 5:
            raise ValueError("Título deve possuir pelo menos 5 caracteres")
        if not descricao:
            raise ValueError("Descrição é obrigatória")
        if len(descricao) < 10:
            raise ValueError("Descrição deve possuir pelo menos 10 caracteres")
        if prioridade not in ["Baixa", "Média", "Alta"]:
            raise ValueError("Prioridade inválida. Permitidos: Baixa, Média, Alta")
        if not usuario_id:
            raise ValueError("Usuário associado é obrigatório")

        usuario = UsuarioRepository.detalhar_usuario(usuario_id)
        if not usuario:
            raise ValueError("Usuário associado não existe")

        # Um usuário não pode possuir mais de cinco chamados com prioridade Alta ativos (não encerrados)
        if prioridade == "Alta":
            ativos_alta = sum(1 for c in usuario.chamados if c.status != "Encerrado" and c.prioridade == "Alta")
            if ativos_alta >= 5:
                raise ValueError("Usuário já possui o limite de 5 chamados ativos com prioridade Alta")

        chamado = Chamados(
            titulo=titulo,
            descricao=descricao,
            prioridade=prioridade,
            status="Aberto",
            data_abertura=datetime.now(),
            usuario_id=usuario_id,
            tecnico_id=dados.get("tecnico_id")
        )
        ChamadoRepository.criar_chamado(chamado)
        return chamado

    @staticmethod
    def atualizar_chamado(id, dados):
        chamado = ChamadoRepository.detalhar_chamado(id)
        if not chamado:
            raise ValueError("Chamado não encontrado")

        novo_status = dados.get("status")
        if novo_status and novo_status != chamado.status:
            if chamado.status == "Encerrado":
                raise ValueError("Não é permitido alterar o status de um chamado Encerrado")
            if chamado.status == "Aberto" and novo_status == "Encerrado":
                raise ValueError("Transição direta de Aberto para Encerrado não é permitida")
            if novo_status not in ["Aberto", "Em atendimento", "Encerrado"]:
                raise ValueError("Status inválido")
            
            if novo_status == "Encerrado":
                dados["data_fechamento"] = datetime.now()

        return ChamadoRepository.atualizar_chamado(id, dados)

    @staticmethod
    def excluir_chamado(id):
        chamado = ChamadoRepository.detalhar_chamado(id)
        if not chamado:
            raise ValueError("Chamado não encontrado")
        return ChamadoRepository.excluir_chamado(id)

    @staticmethod
    def iniciar_chamado(id):
        chamado = ChamadoRepository.detalhar_chamado(id)
        if not chamado:
            raise ValueError("Chamado não encontrado")
        if chamado.status != "Aberto":
            raise ValueError("O chamado só pode ser iniciado se estiver no status Aberto")
        return ChamadoRepository.atualizar_chamado(id, {"status": "Em atendimento"})

    @staticmethod
    def encerrar_chamado(id):
        chamado = ChamadoRepository.detalhar_chamado(id)
        if not chamado:
            raise ValueError("Chamado não encontrado")
        if chamado.status != "Em atendimento":
            raise ValueError("O chamado só pode ser encerrado se estiver no status Em atendimento")
        return ChamadoRepository.atualizar_chamado(id, {
            "status": "Encerrado",
            "data_fechamento": datetime.now()
        })

    @staticmethod
    def listar_chamados_abertos():
        return ChamadoRepository.listar_chamados_abertos()

    @staticmethod
    def listar_chamados_por_prioridade(prioridade):
        if prioridade not in ["Baixa", "Média", "Alta"]:
            raise ValueError("Prioridade inválida")
        return ChamadoRepository.listar_chamados_por_prioridade(prioridade)

    @staticmethod
    def listar_estatisticas():
        return {
            "usuarios": UsuarioRepository.contar_todos_usuarios(),
            "chamados": ChamadoRepository.contar_todos_chamados(),
            "abertos": ChamadoRepository.contar_chamados_por_status("Aberto"),
            "em_atendimento": ChamadoRepository.contar_chamados_por_status("Em atendimento"),
            "encerrados": ChamadoRepository.contar_chamados_por_status("Encerrado")
        }