from pydantic import BaseModel

class TarefaCreate(BaseModel):
    titulo: str
    descricao: str

class TarefaResponse(BaseModel):
    id: str
    titulo: str
    descricao: str
    concluida: bool

    model_config = {
    "from_attributes": True
}