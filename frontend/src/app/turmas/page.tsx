import { EntityPage } from "@/components/EntityPage";

export default function TurmasPage() {
  return <EntityPage title="Turmas" endpoint="turmas" fields={[
    { name: "nome", label: "Nome" },
    { name: "serie", label: "Serie/Ano" },
    { name: "turno", label: "Turno" },
    { name: "capacidade_maxima", label: "Capacidade", type: "number" },
    { name: "status", label: "Status" },
  ]} />;
}
