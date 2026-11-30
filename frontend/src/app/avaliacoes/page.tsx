import { EntityPage } from "@/components/EntityPage";

export default function AvaliacoesPage() {
  return <EntityPage title="Avaliacoes" endpoint="avaliacoes" fields={[
    { name: "turma_disciplina_id", label: "Turma e disciplina", type: "select", optionsEndpoint: "turma-disciplinas", optionLabel: "label" },
    { name: "titulo", label: "Titulo" },
    { name: "descricao", label: "Descricao" },
    { name: "data_avaliacao", label: "Data", type: "date" },
    { name: "valor_maximo", label: "Valor maximo", type: "number" },
  ]} />;
}
