import { EntityPage } from "@/components/EntityPage";

export default function TurmaDisciplinasPage() {
  return <EntityPage title="Turma-disciplinas" endpoint="turma-disciplinas" fields={[
    { name: "turma_id", label: "Turma", type: "select", optionsEndpoint: "turmas", optionLabel: "nome" },
    { name: "disciplina_id", label: "Disciplina", type: "select", optionsEndpoint: "disciplinas", optionLabel: "nome" },
    { name: "professor_id", label: "Professor", type: "select", optionsEndpoint: "professores", optionLabel: "nome" },
  ]} />;
}
