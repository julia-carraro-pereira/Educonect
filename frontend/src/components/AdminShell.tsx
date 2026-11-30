"use client";

import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { useEffect, useState } from "react";

const links = [
  ["Visao geral", "/"],
  ["Alunos", "/alunos"],
  ["Professores", "/professores"],
  ["Turmas", "/turmas"],
  ["Disciplinas", "/disciplinas"],
  ["Periodos", "/periodos-letivos"],
  ["Matriculas", "/matriculas"],
  ["Turma e disciplinas", "/turma-disciplinas"],
  ["Avaliacoes", "/avaliacoes"],
  ["Notas", "/notas"],
  ["Aulas", "/aulas"],
  ["Frequencia", "/frequencia"],
  ["Relatorios", "/relatorios"],
];

const initials = (name: string) => name
  .split(" ")
  .filter(Boolean)
  .slice(0, 2)
  .map((part) => part[0]?.toUpperCase())
  .join("") || "U";

export function AdminShell({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const router = useRouter();
  const [profile, setProfile] = useState("administrador");
  const [name, setName] = useState("");

  useEffect(() => {
    const token = localStorage.getItem("educonnect_token");
    const rawUser = localStorage.getItem("educonnect_user");
    if (!token && pathname !== "/login") {
      router.replace("/login");
      return;
    }
    if (rawUser) {
      const user = JSON.parse(rawUser) as { perfil: string; nome: string };
      setProfile(user.perfil);
      setName(user.nome);
    }
  }, [pathname, router]);

  function logout() {
    localStorage.removeItem("educonnect_token");
    localStorage.removeItem("educonnect_user");
    router.push("/login");
  }

  if (pathname === "/login") {
    return <>{children}</>;
  }

  const allowedLinks = profile === "aluno"
    ? []
    : profile === "professor"
      ? links.filter(([label]) => ["Alunos", "Professores", "Turmas", "Disciplinas", "Periodos letivos", "Matriculas", "Turma-disciplinas"].includes(label) === false)
      : links;

  return (
    <div className="min-h-screen bg-[#f4f7fb] md:flex">
      <aside className="border-b border-slate-200 bg-white md:flex md:w-64 md:min-h-screen md:flex-col md:border-b-0 md:border-r">
        <div className="flex h-20 items-center px-6">
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-violet-600 text-lg font-bold text-white shadow-lg shadow-violet-200">E</div>
          <div className="ml-3">
            <h1 className="text-lg font-bold tracking-tight text-slate-900">EduConnect</h1>
            <p className="text-xs text-slate-400">Gestao escolar</p>
          </div>
        </div>
        <nav className="flex-1 overflow-x-auto px-3 pb-4 md:overflow-y-auto">
          <div className="flex gap-1 md:flex-col">
          {allowedLinks.map(([label, href]) => (
            <Link
              key={href}
              href={href}
              className={`whitespace-nowrap rounded-xl px-3 py-2.5 text-sm font-medium transition md:mb-0.5 ${
                pathname === href
                  ? "bg-violet-50 text-violet-700"
                  : "text-slate-500 hover:bg-slate-50 hover:text-slate-800"
              }`}
            >
              {label}
            </Link>
          ))}
          </div>
        </nav>
        <div className="hidden border-t border-slate-100 p-4 md:block">
          <div className="flex items-center gap-3">
            <div className="flex h-9 w-9 items-center justify-center rounded-full bg-slate-900 text-xs font-bold text-white">{initials(name)}</div>
            <div className="min-w-0">
              <p className="truncate text-sm font-semibold text-slate-800">{name || "Usuario"}</p>
              <p className="text-xs capitalize text-slate-400">{profile}</p>
            </div>
          </div>
        </div>
      </aside>
      <main className="min-w-0 flex-1">
        <header className="sticky top-0 z-20 h-20 border-b border-slate-200/80 bg-white/95 px-4 backdrop-blur md:px-8">
          <div className="flex h-full items-center justify-between">
            <p className="text-sm font-semibold text-slate-700">Sistema academico</p>
            <div className="flex items-center gap-3">
              <span className="hidden rounded-full border border-slate-200 px-3 py-1.5 text-xs font-medium text-slate-500 sm:inline">Online</span>
              <button type="button" onClick={logout} className="rounded-xl border border-slate-200 px-3 py-2 text-sm font-medium text-slate-600 transition hover:border-red-200 hover:bg-red-50 hover:text-red-600">Sair</button>
            </div>
          </div>
        </header>
        <div className="p-4 md:p-6">{children}</div>
      </main>
    </div>
  );
}
