# Entidades do EduConnect

## Convenções gerais

- Todas as entidades possuem chave primária inteira chamada `id`.
- Chaves estrangeiras são obrigatórias quando indicadas.
- Campos de status são representados como texto curto ou enumeração, conforme a necessidade técnica.
- Campos de data utilizam tipos SQLAlchemy adequados a data ou data/hora.
- Exclusões com dependências serão preferencialmente realizadas por inativação.

## Usuario

| Atributo | Tipo sugerido | Restrição |
|---|---|---|
| id | Integer | Chave primária |
| nome | String(120) | Obrigatório |
| email | String(255) | Obrigatório e único |
| password_hash | String(255) | Obrigatório, senha nunca armazenada em texto puro |
| perfil | String(20) | Administrador, professor ou aluno |
| status | String(20) | Ativo ou inativo |
| aluno_id | Integer | Opcional e único, chave estrangeira para `Aluno` |
| professor_id | Integer | Opcional e único, chave estrangeira para `Professor` |

## Aluno

| Atributo | Tipo sugerido | Restrição |
|---|---|---|
| id | Integer | Chave primária |
| nome | String(120) | Obrigatório |
| cpf | String(14) | Obrigatório e único |
| data_nascimento | Date | Obrigatório |
| email | String(255) | Obrigatório e único |
| telefone | String(20) | Opcional |
| endereco | String(255) | Opcional |
| data_cadastro | DateTime | Obrigatório, preenchido na criação |
| status | String(20) | Obrigatório |

Relacionamentos:

- 1:N com `Matricula`
- 1:N com `Nota`
- 1:N com `Frequencia`

## Professor

| Atributo | Tipo sugerido | Restrição |
|---|---|---|
| id | Integer | Chave primária |
| nome | String(120) | Obrigatório |
| cpf | String(14) | Obrigatório e único |
| email | String(255) | Obrigatório e único |
| telefone | String(20) | Opcional |
| formacao | String(255) | Obrigatório |
| data_cadastro | DateTime | Obrigatório, preenchido na criação |
| status | String(20) | Obrigatório |

Relacionamentos:

- 1:N com `TurmaDisciplina`

## Turma

| Atributo | Tipo sugerido | Restrição |
|---|---|---|
| id | Integer | Chave primária |
| nome | String(100) | Obrigatório |
| serie | String(50) | Obrigatório |
| turno | String(20) | Obrigatório |
| capacidade_maxima | Integer | Obrigatório |
| status | String(20) | Obrigatório |

Relacionamentos:

- 1:N com `Matricula`
- 1:N com `TurmaDisciplina`

## Disciplina

| Atributo | Tipo sugerido | Restrição |
|---|---|---|
| id | Integer | Chave primária |
| nome | String(120) | Obrigatório |
| descricao | Text | Opcional |
| carga_horaria | Integer | Obrigatório |
| status | String(20) | Obrigatório |

Relacionamentos:

- 1:N com `TurmaDisciplina`

## PeriodoLetivo

| Atributo | Tipo sugerido | Restrição |
|---|---|---|
| id | Integer | Chave primária |
| ano | Integer | Obrigatório |
| data_inicio | Date | Obrigatório |
| data_fim | Date | Obrigatório |
| status | String(20) | Obrigatório |

Relacionamentos:

- 1:N com `Matricula`

## Matricula

| Atributo | Tipo sugerido | Restrição |
|---|---|---|
| id | Integer | Chave primária |
| aluno_id | Integer | Obrigatório, chave estrangeira para `Aluno` |
| turma_id | Integer | Obrigatório, chave estrangeira para `Turma` |
| periodo_letivo_id | Integer | Obrigatório, chave estrangeira para `PeriodoLetivo` |
| data_matricula | Date | Obrigatório |
| status | String(20) | Obrigatório |

Restrição adicional:

- A combinação `aluno_id`, `turma_id` e `periodo_letivo_id` deve ser única.

## TurmaDisciplina

| Atributo | Tipo sugerido | Restrição |
|---|---|---|
| id | Integer | Chave primária |
| turma_id | Integer | Obrigatório, chave estrangeira para `Turma` |
| disciplina_id | Integer | Obrigatório, chave estrangeira para `Disciplina` |
| professor_id | Integer | Obrigatório, chave estrangeira para `Professor` |

Restrição adicional:

- A combinação `turma_id` e `disciplina_id` deve ser única.

Relacionamentos:

- 1:N com `Avaliacao`
- 1:N com `Aula`

## Avaliacao

| Atributo | Tipo sugerido | Restrição |
|---|---|---|
| id | Integer | Chave primária |
| turma_disciplina_id | Integer | Obrigatório, chave estrangeira para `TurmaDisciplina` |
| titulo | String(120) | Obrigatório |
| descricao | Text | Opcional |
| data_avaliacao | Date | Obrigatório |
| valor_maximo | Numeric(5, 2) | Obrigatório e positivo |

Relacionamentos:

- 1:N com `Nota`

## Nota

| Atributo | Tipo sugerido | Restrição |
|---|---|---|
| id | Integer | Chave primária |
| avaliacao_id | Integer | Obrigatório, chave estrangeira para `Avaliacao` |
| aluno_id | Integer | Obrigatório, chave estrangeira para `Aluno` |
| valor_obtido | Numeric(5, 2) | Obrigatório |
| observacao | Text | Opcional |

Restrição adicional:

- A combinação `avaliacao_id` e `aluno_id` deve ser única.
- O valor obtido não pode ser negativo nem superior ao valor máximo da avaliação.

## Aula

| Atributo | Tipo sugerido | Restrição |
|---|---|---|
| id | Integer | Chave primária |
| turma_disciplina_id | Integer | Obrigatório, chave estrangeira para `TurmaDisciplina` |
| data | Date | Obrigatório |
| conteudo | Text | Opcional |
| quantidade_aulas | Integer | Obrigatório e maior que zero |

Relacionamentos:

- 1:N com `Frequencia`

## Frequencia

| Atributo | Tipo sugerido | Restrição |
|---|---|---|
| id | Integer | Chave primária |
| aula_id | Integer | Obrigatório, chave estrangeira para `Aula` |
| aluno_id | Integer | Obrigatório, chave estrangeira para `Aluno` |
| situacao | String(10) | Obrigatório: `presente` ou `ausente` |

Restrição adicional:

- A combinação `aula_id` e `aluno_id` deve ser única.

## Diagrama textual dos relacionamentos

```text
Aluno 1 ---- N Matricula N ---- 1 Turma
Turma 1 ---- N TurmaDisciplina N ---- 1 Disciplina
Professor 1 ---- N TurmaDisciplina
PeriodoLetivo 1 ---- N Matricula

TurmaDisciplina 1 ---- N Avaliacao 1 ---- N Nota N ---- 1 Aluno
TurmaDisciplina 1 ---- N Aula 1 ---- N Frequencia N ---- 1 Aluno
```
