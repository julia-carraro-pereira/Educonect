# EduConnect

O EduConnect é um sistema web de gestão acadêmica e administrativa para instituições de ensino. Ele reúne cadastro de alunos e professores, turmas, disciplinas, períodos letivos, matrículas, avaliações, notas e frequência.

## Tecnologias

### Backend

- Python
- Flask
- SQLAlchemy 2.x
- PostgreSQL
- Flask-CORS

### Frontend

- React
- Next.js
- Tailwind CSS
- TypeScript

### Versionamento

- Git
- GitHub

## Pré-requisitos

- Python 3.11 ou superior
- uv
- Node.js 20 ou superior
- npm
- PostgreSQL 14 ou superior
- Git

## Estrutura

```text
educonect/
├── backend/
│   ├── models/
│   ├── services/
│   ├── routes/
│   ├── config/
│   ├── app.py
│   ├── pyproject.toml
│   ├── uv.lock
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   ├── services/
│   │   └── hooks/
│   ├── package.json
│   └── .env.example
├── docs/
│   ├── minimundo.md
│   ├── entities.md
│   └── architecture.md
├── .gitignore
└── README.md
```

## Clonar o repositório

```powershell
git clone https://github.com/SEU_USUARIO/educonnect.git
cd educonnect
```

Substitua `SEU_USUARIO` pelo nome do usuário ou organização no GitHub.

## Configurar o PostgreSQL

Crie um usuário e o banco de dados no PostgreSQL:

```sql
CREATE USER educonnect WITH PASSWORD 'change-me';
CREATE DATABASE educonnect OWNER educonnect;
```

Troque `change-me` por uma senha segura antes de utilizar o ambiente real.

## Configurar o backend

```powershell
cd backend
uv python install
uv sync
Copy-Item .env.example .env
uv run python app.py
```

O `uv` cria e gerencia o ambiente virtual local do backend. As dependências ficam declaradas em `pyproject.toml` e reproduzidas pelo arquivo `uv.lock`.

Edite `.env` e configure a URL do banco:

```text
DATABASE_URL=postgresql+psycopg2://educonnect:change-me@localhost:5432/educonnect
SECRET_KEY=uma-chave-aleatoria-longa
CORS_ORIGINS=http://localhost:3000
```

Sem `DATABASE_URL`, o backend utiliza SQLite apenas para desenvolvimento e testes locais.

O backend cria as tabelas automaticamente na inicialização e ficará disponível em `http://localhost:5000`.

Verificação rápida:

```text
GET http://localhost:5000/
```

## Configurar o frontend

Em outro terminal:

```powershell
cd frontend
Copy-Item .env.example .env.local
npm install
npm run dev
```

Configure `.env.local`:

```text
NEXT_PUBLIC_API_URL=http://localhost:5000
```

A interface ficará disponível em `http://localhost:3000`.

## Primeiro acesso

Na página de login, utilize **Criar administrador inicial**. Essa operação só cria um administrador enquanto não houver usuários cadastrados.

As senhas são armazenadas com hash seguro e nunca em texto puro. A sessão é representada por um token enviado no cabeçalho `Authorization: Bearer <token>`.

## Perfis

- **Administrador:** gerenciamento geral e relatórios.
- **Professor:** avaliações, notas, aulas e frequência das atribuições acadêmicas.
- **Aluno:** consulta de dados próprios por meio dos endpoints acadêmicos dedicados.

## Principais endpoints

- `GET /`
- `GET /api/health`
- `POST /api/auth/bootstrap`
- `POST /api/auth/login`
- `GET /api/auth/me`
- `GET /api/dashboard`
- CRUD em `/api/alunos`
- CRUD em `/api/professores`
- CRUD em `/api/turmas`
- CRUD em `/api/disciplinas`
- CRUD em `/api/periodos-letivos`
- CRUD em `/api/matriculas`
- CRUD em `/api/turma-disciplinas`
- CRUD em `/api/avaliacoes`
- CRUD em `/api/notas`
- CRUD em `/api/aulas`
- CRUD em `/api/frequencias`

## Testes locais

Backend:

```powershell
cd backend
uv run python -c "from app import app; c=app.test_client(); print(c.get('/').status_code, c.get('/api/health').status_code)"
```

Frontend:

```powershell
cd frontend
npm run build
```

## Dados de demonstração

O projeto inclui um script idempotente para adicionar dados de demonstração sem duplicar registros:

```powershell
cd backend
python seed_demo.py
```

O script adiciona dados em alunos, professores, turmas, disciplinas, períodos letivos, matrículas, turma-disciplinas, avaliações, aulas, notas e frequência.
## Como realizar o login
Usuário: thecarraro
email: manuelacarraropereira
senha: thecarraro
