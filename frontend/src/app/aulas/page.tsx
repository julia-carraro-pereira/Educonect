import { EntityPage } from "@/components/EntityPage";

export default function AulasPage() {
  return <EntityPage title="Aulas" endpoint="aulas" fields={[
    { name: "turma_disciplina_id", label: "Turma e disciplina", type: "select", optionsEndpoint: "turma-disciplinas", optionLabel: "label" },
    { name: "data", label: "Data", type: "date" },
    { name: "conteudo", label: "Conteudo" },
    { name: "quantidade_aulas", label: "Quantidade de aulas", type: "number" },
  ]} />;
}
