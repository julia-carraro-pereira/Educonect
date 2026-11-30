import { EntityPage } from "@/components/EntityPage";

export default function FrequenciaPage() {
  return <EntityPage title="Frequencia" endpoint="frequencias" fields={[
    { name: "aula_id", label: "Aula", type: "select", optionsEndpoint: "aulas", optionLabel: "label" },
    { name: "aluno_id", label: "Aluno", type: "select", optionsEndpoint: "alunos", optionLabel: "nome" },
    { name: "situacao", label: "Situacao" },
  ]} />;
}
