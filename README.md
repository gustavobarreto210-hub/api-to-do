# API To-Do — FastAPI

Uma API RESTful desenvolvida com FastAPI para gerenciamento de tarefas (To-Do List), utilizando CRUD completo, logs da aplicação, status codes HTTP adequados e integração com banco de dados usando SQLAlchemy.

---

# 🚀 Tecnologias Utilizadas

- Python 3
- FastAPI
- SQLAlchemy
- Uvicorn
- Pydantic
- SQLite
- Logging

---

# 📚 Conceitos Aplicados

- API RESTful
- CRUD
- Status Codes HTTP
- Logging
- Persistência de dados
- ORM (SQLAlchemy)
- Validação de dados

---

# 📁 Estrutura do Projeto

```bash
to-do-api/
│
├── main.py
├── models.py
├── schemas.py
├── database.py
├── app.log
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Instalação do Projeto

## 🐧 Linux (Fedora)

### Atualizar sistema

```bash
sudo dnf update
```

### Instalar Python

```bash
sudo dnf install python3
```

### Criar ambiente virtual

```bash
python3 -m venv .venv
```

### Ativar ambiente virtual

```bash
source .venv/bin/activate
```

---

## 🪟 Windows

### Criar ambiente virtual

```powershell
python -m venv .venv
```

### Ativar ambiente virtual

```powershell
.venv\Scripts\activate
```

---

# 📦 Instalação das Dependências

```bash
pip install fastapi uvicorn sqlalchemy
```

---

# ▶️ Executando a Aplicação

```bash
uvicorn main:app --reload
```

---

# 🌐 Acessando a API

## Swagger UI

```text
http://127.0.0.1:8000/docs
```

## Redoc

```text
http://127.0.0.1:8000/redoc
```

---

# 🧠 Funcionalidades da API

## ✅ Criar tarefa

```http
POST /tarefas
```

## ✅ Listar tarefas

```http
GET /tarefas
```

## ✅ Buscar tarefa por ID

```http
GET /tarefas/{tarefa_id}
```

## ✅ Atualizar tarefa

```http
PUT /tarefas/{tarefa_id}
```

## ✅ Concluir tarefa

```http
PATCH /tarefas/{tarefa_id}/concluir
```

## ✅ Deletar tarefa

```http
DELETE /tarefas/{tarefa_id}
```

---

# 📌 Exemplo de JSON

## Criar tarefa

```json
{
  "titulo": "Estudar FastAPI",
  "descricao": "Aprender APIs RESTful com Python"
}
```

---

# 📊 Status Codes Utilizados

| Método | Status Code | Significado |
|---|---|---|
| POST | 201 Created | Recurso criado |
| GET | 200 OK | Sucesso |
| GET vazio | 204 No Content | Nenhum dado encontrado |
| PUT | 200 OK | Atualização realizada |
| PUT sem alteração | 204 No Content | Nenhuma alteração |
| PATCH | 200 OK | Atualização parcial |
| DELETE | 204 No Content | Recurso removido |
| Erros | 404 Not Found | Recurso não encontrado |

---

# 📝 Sistema de Logs

A aplicação utiliza logs para monitoramento de eventos importantes.

## Configuração

```python
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename="app.log",
    filemode="a",
)
```

---

# 📄 Exemplos de Logs

```text
2026-05-20 12:30:15 - INFO - Criando tarefa: Estudar FastAPI
2026-05-20 12:31:02 - INFO - Tarefa criada com ID: 1
2026-05-20 12:35:10 - WARNING - Tarefa não encontrada
```

---

# 🗄️ Banco de Dados

A API utiliza SQLite com SQLAlchemy.

## Criação automática das tabelas

```python
models.Base.metadata.create_all(bind=engine)
```

---

# 🔥 Conceitos REST Aplicados

## Métodos HTTP

| Método | Função |
|---|---|
| GET | Buscar dados |
| POST | Criar recurso |
| PUT | Atualizar recurso |
| PATCH | Atualização parcial |
| DELETE | Remover recurso |

---

# 🧪 Testes da API

## Teste GET com Siege

```bash
siege -r 10 -c 2 http://127.0.0.1:8000/tarefas
```

## Teste POST com cURL

```bash
curl -X POST http://127.0.0.1:8000/tarefas \
-H "Content-Type: application/json" \
-d '{"titulo":"Estudar","descricao":"Aprender FastAPI"}'
```

---

# 🔒 .gitignore

```gitignore
.venv/
__pycache__/
*.pyc
app.log
```

---

# 👨‍💻 Autor

Gustavo Barreto Gomes

---

# 📌 Objetivo do Projeto

Este projeto foi desenvolvido com foco em aprendizado prático de:

- Desenvolvimento backend
- APIs RESTful
- Python
- FastAPI
- Banco de dados
- Logs
- Estruturação de projetos reais
