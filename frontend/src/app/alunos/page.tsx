import { EntityPage } from "@/components/EntityPage";

export default function AlunosPage() {
  return <EntityPage title="Alunos" endpoint="alunos" fields={[
    { name: "nome", label: "Nome" },
    { name: "cpf", label: "CPF" },
    { name: "data_nascimento", label: "Data de nascimento", type: "date" },
    { name: "email", label: "Email" },
    { name: "telefone", label: "Telefone" },
    { name: "endereco", label: "Endereco" },
    { name: "status", label: "Status" },
  ]} />;
}
