# Minimundo do EduConnect

## Objetivo

O EduConnect centraliza o gerenciamento acadêmico e administrativo de uma instituição de ensino. A aplicação organiza cadastros institucionais, vínculos acadêmicos, avaliações, notas e frequência, além de disponibilizar consultas e relatórios para acompanhar o desempenho dos estudantes.

## Visões dos usuários

### Administrador

O administrador possui acesso geral ao sistema. Ele cadastra e gerencia alunos, professores, disciplinas, turmas, períodos letivos e matrículas. Também configura vínculos entre turmas, disciplinas e professores e consulta os relatórios acadêmicos da instituição.

### Professor

O professor visualiza as turmas e disciplinas vinculadas ao seu cadastro. Ele registra avaliações, notas e aulas, além de registrar a presença ou ausência dos alunos nas aulas. O professor não deve ter acesso administrativo a dados fora de suas atribuições.

### Aluno

O aluno consulta suas próprias notas, frequência e informações acadêmicas. Ele não deve visualizar registros acadêmicos de outros alunos.

## Cadastro e organização acadêmica

Cada aluno possui dados pessoais, CPF, informações de contato e status. Cada professor possui dados cadastrais, formação e status.

Os períodos letivos representam intervalos acadêmicos identificados pelo ano e pelas datas de início e término. As turmas agrupam alunos em uma série ou ano escolar, possuem identificação, turno, capacidade máxima e status.

As disciplinas possuem nome, descrição, carga horária e status. Um vínculo denominado turma-disciplina relaciona uma turma, uma disciplina e o professor responsável por ela.

## Matrículas

Uma matrícula associa um aluno a uma turma em um período letivo específico e registra a data e o status da matrícula. A mesma associação não deve ser duplicada dentro do mesmo período.

O histórico de matrículas permite que o administrador acompanhe a trajetória acadêmica do aluno em diferentes turmas e períodos.

## Avaliações e notas

Uma avaliação pertence a um vínculo entre turma e disciplina e contém título, descrição, data e valor máximo. A nota associa uma avaliação a um aluno e registra o valor obtido e uma observação opcional.

Um aluno não pode receber duas notas para a mesma avaliação. As médias acadêmicas poderão ser calculadas a partir das notas registradas, respeitando a aplicação dos critérios institucionais definidos durante a implementação.

## Aulas e frequência

Uma aula pertence a um vínculo turma-disciplina e registra data, conteúdo e quantidade de aulas. A frequência associa cada aluno à aula e informa se ele estava presente ou ausente.

Cada aluno deve possuir apenas um registro de frequência por aula. O percentual de frequência pode ser obtido pela proporção entre presenças e registros válidos em uma turma ou para um aluno específico.

## Consultas e relatórios

O sistema apresenta indicadores no dashboard, como quantidade de alunos, professores, turmas e matrículas ativas. Também apresenta dados agregados de frequência e desempenho.

Os relatórios abrangem alunos matriculados, alunos por turma, notas por disciplina, frequência e desempenho acadêmico.

## Regras gerais

- CPF deve ser único.
- E-mails não podem ser duplicados dentro do mesmo tipo de cadastro.
- Exclusões permanentes devem ser evitadas quando houver dependências acadêmicas; preferir a inativação para registros com histórico.
- Status deve indicar se o cadastro está ativo ou inativo.
- Uma turma-disciplina deve ter combinação única de turma e disciplina.
- Matrículas, notas e frequências não podem ser duplicadas conforme suas respectivas restrições.
- Operações devem validar dados obrigatórios, referências existentes e integridade entre os registros.
