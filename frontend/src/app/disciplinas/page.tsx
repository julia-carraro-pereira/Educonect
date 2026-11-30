import { EntityPage } from "@/components/EntityPage";

export default function DisciplinasPage() {
  return <EntityPage title="Disciplinas" endpoint="disciplinas" fields={[
    { name: "nome", label: "Nome" },
    { name: "descricao", label: "Descricao" },
    { name: "carga_horaria", label: "Carga horaria", type: "number" },
    { name: "status", label: "Status" },
  ]} />;
}
