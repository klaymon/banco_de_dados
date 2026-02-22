# Banco de Dados - Portfolio

Projeto de exemplo com SQLAlchemy, modelos **Usuario** e **Livro**, usando SQLite por padrão.

## Estrutura

```
.
├── db.py          # Configuração do engine e sessão
├── models.py      # Modelos Usuario e Livro
├── main.py        # Exemplo de CRUD
├── requirements.txt
├── scripts/
│   └── seed.py    # Popular banco com dados de teste
└── db.sqlite3     # Banco SQLite (gerado)
```

## Setup

### 1. Criar ambiente virtual

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 2. Instalar dependências

```powershell
pip install -r requirements.txt
```

### 3. Inicializar banco

```powershell
python -c "from db import init_db; init_db()"
```

### 4. (Opcional) Popular dados de teste

```powershell
python scripts/seed.py
```

### 5. Rodar exemplo CRUD

```powershell
python main.py
```

## Modelos

- **Usuario**: `id`, `nome`, `email` (único), `senha`, `ativo`
- **Livro**: `id`, `titulo`, `qtde_estoque`, `dono_id` (FK → usuarios.id)

## Usar Postgres/MySQL

Defina a variável de ambiente `DATABASE_URL`:

```powershell
$env:DATABASE_URL = "postgresql://user:pass@localhost/dbname"
python -c "from db import init_db; init_db()"
```

## Migrações (opcional)

Para migrações formais em produção, recomenda-se [Alembic](https://alembic.sqlalchemy.org/):

```powershell
pip install alembic
alembic init alembic
```

Depois, configure `alembic.ini` e `alembic/env.py` para usar os modelos de `models.py`.
