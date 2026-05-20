from fastapi import FastAPI, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas
import logging

# Criar tabelas
models.Base.metadata.create_all(bind=engine)

# Configuração de log
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename="app.log",
    filemode="a",
)

logger = logging.getLogger(__name__)

app = FastAPI()

# Conexão com banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ➕ POST - criar tarefa
@app.post(
    "/tarefas",
    status_code=status.HTTP_201_CREATED,
    response_model=schemas.TarefaResponse,
)
def criar_tarefa(tarefa: schemas.TarefaCreate, db: Session = Depends(get_db)):
    logger.info(f"Criando tarefa: {tarefa.titulo}")

    nova = models.Tarefa(**tarefa.dict())
    db.add(nova)
    db.commit()
    db.refresh(nova)

    logger.info(f"Tarefa criada com ID: {nova.id}")

    return nova


# 🔍 GET - listar tarefas
@app.get(
    "/tarefas",
    response_model=list[schemas.TarefaResponse],
)
def listar_tarefas(db: Session = Depends(get_db)):
    logger.info("Listando tarefas")

    tarefas = db.query(models.Tarefa).all()

    return tarefas  # retorna lista vazia se não houver


# 🔍 GET - buscar por ID
@app.get(
    "/tarefas/{tarefa_id}",
    response_model=schemas.TarefaResponse,
)
def buscar_tarefa(tarefa_id: str, db: Session = Depends(get_db)):
    logger.info(f"Buscando tarefa ID: {tarefa_id}")

    tarefa = db.query(models.Tarefa).filter(models.Tarefa.id == tarefa_id).first()

    if not tarefa:
        logger.warning(f"Tarefa não encontrada: {tarefa_id}")
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    return tarefa


# ✏️ PUT - atualizar
@app.put(
    "/tarefas/{tarefa_id}",
    response_model=schemas.TarefaResponse,
)
def atualizar_tarefa(
    tarefa_id: str, dados: schemas.TarefaCreate, db: Session = Depends(get_db)
):
    logger.info(f"Atualizando tarefa: {tarefa_id}")

    tarefa = db.query(models.Tarefa).filter(models.Tarefa.id == tarefa_id).first()

    if not tarefa:
        logger.warning(f"Tarefa não encontrada para atualização: {tarefa_id}")
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    if tarefa.titulo == dados.titulo and tarefa.descricao == dados.descricao:
        logger.info(f"Nenhuma alteração na tarefa: {tarefa_id}")
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    tarefa.titulo = dados.titulo
    tarefa.descricao = dados.descricao

    db.commit()
    db.refresh(tarefa)

    logger.info(f"Tarefa atualizada: {tarefa_id}")

    return tarefa


# ✔️ PATCH - concluir tarefa
@app.patch(
    "/tarefas/{tarefa_id}/concluir",
    status_code=status.HTTP_204_NO_CONTENT,
)
def concluir_tarefa(tarefa_id: str, db: Session = Depends(get_db)):
    logger.info(f"Concluindo tarefa: {tarefa_id}")

    tarefa = db.query(models.Tarefa).filter(models.Tarefa.id == tarefa_id).first()

    if not tarefa:
        logger.warning(f"Tarefa não encontrada: {tarefa_id}")
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    tarefa.concluida = True
    db.commit()

    logger.info(f"Tarefa concluída: {tarefa_id}")

    return Response(status_code=status.HTTP_204_NO_CONTENT)


# ❌ DELETE - remover tarefa
@app.delete("/tarefas/{tarefa_id}")
def deletar_tarefa(tarefa_id: str, db: Session = Depends(get_db)):
    logger.info(f"Deletando tarefa: {tarefa_id}")

    tarefa = db.query(models.Tarefa).filter(models.Tarefa.id == tarefa_id).first()

    if not tarefa:
        logger.warning(f"Tarefa não encontrada para deleção: {tarefa_id}")
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")

    db.delete(tarefa)
    db.commit()

    logger.info(f"Tarefa deletada: {tarefa_id}")

    return Response(status_code=status.HTTP_204_NO_CONTENT)