from database import db

class Chamados(db.Model):
    __tablename__ = 'chamados'

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    prioridade = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(20), nullable=False, default='Aberto')
    tecnico_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=True)
    data_abertura = db.Column(db.DateTime, nullable=False)
    data_fechamento = db.Column(db.DateTime, nullable=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)

    tecnico = db.relationship('Usuarios', foreign_keys=[tecnico_id], backref='chamados_como_tecnico')

    def to_dict(self):
        return {
            'id': self.id,
            'titulo': self.titulo,
            'descricao': self.descricao,
            'prioridade': self.prioridade,
            'status': self.status,
            'tecnico_id': self.tecnico_id,
            'data_abertura': self.data_abertura.isoformat(),
            'data_fechamento': self.data_fechamento.isoformat() if self.data_fechamento else None,
            'usuario_id': self.usuario_id
        }
