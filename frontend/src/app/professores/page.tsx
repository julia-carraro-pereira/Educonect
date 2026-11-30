import { EntityPage } from "@/components/EntityPage";

export default function ProfessoresPage() {
  return <EntityPage title="Professores" endpoint="professores" fields={[
    { name: "nome", label: "Nome" },
    { name: "cpf", label: "CPF" },
    { name: "email", label: "Email" },
    { name: "telefone", label: "Telefone" },
    { name: "formacao", label: "Formacao" },
    { name: "status", label: "Status" },
  ]} />;
}
