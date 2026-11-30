import { EntityPage } from "@/components/EntityPage";

export default function PeriodosPage() {
  return <EntityPage title="Periodos letivos" endpoint="periodos-letivos" fields={[
    { name: "ano", label: "Ano", type: "number" },
    { name: "data_inicio", label: "Inicio", type: "date" },
    { name: "data_fim", label: "Fim", type: "date" },
    { name: "status", label: "Status" },
  ]} />;
}
