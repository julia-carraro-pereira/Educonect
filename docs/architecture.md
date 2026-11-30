# Arquitetura do EduConnect

## Visão geral

O EduConnect será dividido em duas aplicações integradas:

- Backend em Flask, responsável pelas regras de negócio, persistência e autorização da API.
- Frontend em Next.js com React e Tailwind CSS, responsável pela interface administrativa e pelo consumo da API.

O MySQL armazenará os dados acadêmicos e administrativos. A comunicação ocorrerá via HTTP com respostas JSON.

## Tecnologias obrigatórias

### Backend

- Python
- uv para gerenciamento do ambiente e das dependências Python
- Flask
- SQLAlchemy 2.x
- MySQL
- Flask-CORS

### Frontend

- React
- Next.js
- Tailwind CSS

### Versionamento

- Git
- GitHub

## Estrutura planejada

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
└── .gitignore
```

## Arquitetura do backend

O backend seguirá obrigatoriamente três camadas:

### Models

Os modelos serão definidos com SQLAlchemy 2.x usando `DeclarativeBase`, `Mapped`, `mapped_column`, `ForeignKey` e `relationship`. Essa camada representa as tabelas e seus relacionamentos.

### Services

Os serviços concentrarão as regras de negócio:

- validações de dados;
- cadastro, consulta, atualização e inativação;
- regras de unicidade e integridade;
- cálculos de média e frequência;
- verificações de autorização quando necessárias.

As rotas não conterão regras de negócio relevantes.

### Routes

As rotas serão organizadas em Blueprints por domínio funcional. Cada endpoint utilizará métodos HTTP adequados e retornará JSON com códigos HTTP consistentes.

Exemplos de domínios:

- alunos;
- professores;
- turmas;
- disciplinas;
- períodos letivos;
- matrículas;
- turma-disciplina;
- avaliações;
- notas;
- aulas;
- frequência;
- dashboard;
- relatórios;
- autenticação.

## Comunicação

O fluxo esperado será:

```text
Frontend Next.js
  -> requisição HTTP
  -> Flask Blueprint
  -> Service
  -> SQLAlchemy Model
  -> MySQL
  -> SQLAlchemy Model
  -> Service
  -> resposta JSON
  -> Frontend
```

Flask-CORS permitirá chamadas ao backend conforme a configuração de origens permitidas.

## Persistência

A conexão com MySQL será configurada por variáveis de ambiente. Credenciais não serão incluídas no código-fonte.

O acesso ao banco utilizará SQLAlchemy 2.x, com transações controladas pelos serviços. Erros de persistência serão convertidos em respostas claras pela API.

## Autenticação e autorização

A aplicação terá usuários associados aos perfis:

- administrador;
- professor;
- aluno.

As senhas serão armazenadas por meio de hash seguro, nunca em texto puro. Os endpoints serão protegidos conforme o perfil autorizado. O aluno só poderá consultar seus próprios dados acadêmicos.

O acesso inicial poderá criar um único administrador por meio do endpoint de bootstrap enquanto não existir nenhum usuário. As demais sessões serão autenticadas por token bearer com validade limitada.

## Frontend

O frontend será organizado em:

- páginas no diretório `src/app`;
- componentes reutilizáveis em `src/components`;
- comunicação HTTP em `src/services`;
- estados compartilhados ou operações reutilizáveis em `src/hooks`.

As páginas principais serão dashboard, alunos, professores, turmas, disciplinas, períodos letivos, matrículas, avaliações, notas, frequência e relatórios.

O layout administrativo deverá conter menu lateral, cabeçalho, cards, tabelas, formulários, filtros, estados de carregamento, estados vazios e mensagens de sucesso ou erro.

## Responsividade e identidade visual

O Tailwind CSS será utilizado em toda a estilização. A interface usará azul escuro como cor principal, azul claro como secundária, branco como fundo, cinza para apoio, verde para estados positivos e vermelho para alertas e erros.

## Validação e tratamento de erros

Os formulários validarão campos no frontend antes da requisição. O backend também validará dados obrigatórios, formatos, referências e regras de negócio.

Erros esperados serão retornados em JSON com mensagens claras e código HTTP apropriado. A interface exibirá estados de erro sem apresentar dados simulados como resultados reais.
