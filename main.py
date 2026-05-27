from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import models
import schemas

from database import engine, SessionLocal
from models import Tarefa


models.Base.metadata.create_all(bind=engine)

app = FastAPI()


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# conexão banco
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# rota inicial
@app.get("/")
def home():
    return {"mensagem": "API TO-DO funcionando"}


# listar tarefas
@app.get("/tarefas", response_model=list[schemas.TarefaResponse])
def listar_tarefas(db: Session = Depends(get_db)):

    tarefas = db.query(Tarefa).all()

    return tarefas


# criar tarefa
@app.post("/tarefas", response_model=schemas.TarefaResponse)
def criar_tarefa(
    tarefa: schemas.TarefaCreate,
    db: Session = Depends(get_db)
):

    nova_tarefa = Tarefa(
        titulo=tarefa.titulo,
        descricao=tarefa.descricao,
        concluida=False
    )

    db.add(nova_tarefa)
    db.commit()
    db.refresh(nova_tarefa)

    return nova_tarefa


# editar tarefa
@app.put("/tarefas/{tarefa_id}")
def editar_tarefa(
    tarefa_id: str,
    tarefa: schemas.TarefaCreate,
    db: Session = Depends(get_db)
):

    tarefa_db = (
        db.query(Tarefa)
        .filter(Tarefa.id == tarefa_id)
        .first()
    )

    if not tarefa_db:
        raise HTTPException(
            status_code=404,
            detail="Tarefa não encontrada"
        )

    tarefa_db.titulo = tarefa.titulo
    tarefa_db.descricao = tarefa.descricao

    db.commit()
    db.refresh(tarefa_db)

    return tarefa_db


# deletar tarefa
@app.delete("/tarefas/{tarefa_id}")
def deletar_tarefa(
    tarefa_id: str,
    db: Session = Depends(get_db)
):

    tarefa = (
        db.query(Tarefa)
        .filter(Tarefa.id == tarefa_id)
        .first()
    )

    if not tarefa:
        raise HTTPException(
            status_code=404,
            detail="Tarefa não encontrada"
        )

    db.delete(tarefa)
    db.commit()

    return {"mensagem": "Tarefa deletada"}