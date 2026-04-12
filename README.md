readme server # API de usuários e produtos (PUC)

API REST em **FastAPI** com **SQLModel** e **SQLite**: cadastro de usuários, autenticação por JWT (Bearer) e CRUD de produtos associados ao utilizador autenticado.

---

## Requisitos

- **Python 3.11** ou superior
- [uv](https://docs.astral.sh/uv/) (recomendado) ou `pip` + ambiente virtual

---

## Configuração do ambiente local

1. **Clonar o repositório** (ou copiar a pasta do projeto).

2. **Entrar na pasta raiz do projeto** (onde está o `pyproject.toml`).

3. **Criar e ativar um ambiente virtual** (se não usar `uv` para gerir o ambiente):

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate   # Linux / macOS
   # .venv\Scripts\activate    # Windows
   ```

---

## Instalação das dependências

### Com uv

```bash
cd /MVP-SERVER
uv sync
```

### Com pip

```bash
cd /MVP-SERVER
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

---

## Inicialização do servidor

Na raiz do projeto:

### Com uv

```bash
uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### Com o ambiente virtual ativado

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

- **API:** [http://127.0.0.1:8000](http://127.0.0.1:8000)
- **Documentação interativa (Swagger):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **OpenAPI JSON:** [http://127.0.0.1:8000/openapi.json](http://127.0.0.1:8000/openapi.json)

Na primeira execução é criada a base de dados **SQLite** `database.db` na raiz do projeto (definida em `app/database.py`).

---

## Endpoints principais (resumo)

| Método   | Caminho          | Descrição                          |
| -------- | ---------------- | ---------------------------------- |
| `POST`   | `/users`         | Registo (corpo em form-urlencoded) |
| `POST`   | `/login`         | Login (form-urlencoded) → JWT      |
| `GET`    | `/products`      | Lista produtos (requer JWT)        |
| `POST`   | `/products`      | Cria produto (requer JWT)          |
| `DELETE` | `/products/{id}` | Remove produto (requer JWT)        |

Para rotas protegidas, enviar o cabeçalho `Authorization: Bearer <token>`.

---

## Estrutura relevante

- `app/main.py` — aplicação FastAPI e routers
- `app/routers/` — rotas (`auth`, `users`, `products`)
- `app/models/` — modelos SQLModel
- `app/schemas/` — esquemas Pydantic / SQLModel para entrada e saída
- `app/security.py` — JWT e passwords (bcrypt)
- `pyproject.toml` — dependências do projeto
