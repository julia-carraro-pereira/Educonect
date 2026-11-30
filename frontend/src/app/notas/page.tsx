import { EntityPage } from "@/components/EntityPage";

export default function NotasPage() {
  return <EntityPage title="Notas" endpoint="notas" fields={[
    { name: "avaliacao_id", label: "Avaliacao", type: "select", optionsEndpoint: "avaliacoes", optionLabel: "titulo" },
    { name: "aluno_id", label: "Aluno", type: "select", optionsEndpoint: "alunos", optionLabel: "nome" },
    { name: "valor_obtido", label: "Valor obtido", type: "number" },
    { name: "observacao", label: "Observacao" },
  ]} />;
}
