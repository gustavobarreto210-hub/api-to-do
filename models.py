from sqlalchemy import Column, String, Boolean
import uuid
from database import Base

class Tarefa(Base):
    __tablename__ = "tarefas"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    titulo = Column(String)
    descricao = Column(String)
    concluida = Column(Boolean, default=False)