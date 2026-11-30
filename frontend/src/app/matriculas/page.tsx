import { EntityPage } from "@/components/EntityPage";

export default function MatriculasPage() {
  return <EntityPage title="Matriculas" endpoint="matriculas" fields={[
    { name: "aluno_id", label: "Aluno", type: "select", optionsEndpoint: "alunos", optionLabel: "nome" },
    { name: "turma_id", label: "Turma", type: "select", optionsEndpoint: "turmas", optionLabel: "nome" },
    { name: "periodo_letivo_id", label: "Periodo letivo", type: "select", optionsEndpoint: "periodos-letivos", optionLabel: "ano" },
    { name: "data_matricula", label: "Data da matricula", type: "date" },
    { name: "status", label: "Status" },
  ]} />;
}
