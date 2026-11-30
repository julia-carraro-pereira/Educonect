"use client";

import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";
import { api } from "@/services/api";

type LoginResponse = {
  token: string;
  usuario: { perfil: string; nome: string };
};

export default function LoginPage() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [name, setName] = useState("");
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  async function login(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    setMessage("");
    try {
      const result = await api.post<LoginResponse>("/api/auth/login", { email, password });
      localStorage.setItem("educonnect_token", result.token);
      localStorage.setItem("educonnect_user", JSON.stringify(result.usuario));
      router.push("/");
    } catch (err) {
      setMessage(err instanceof Error ? err.message : "Erro ao entrar.");
    } finally {
      setLoading(false);
    }
  }

  async function bootstrap() {
    setLoading(true);
    setMessage("");
    try {
      await api.post("/api/auth/bootstrap", { nome: name || "Administrador", email, password });
      setMessage("Administrador inicial criado. Entre com os dados informados.");
    } catch (err) {
      setMessage(err instanceof Error ? err.message : "Erro ao criar administrador.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="grid min-h-screen bg-[#f4f7fb] lg:grid-cols-[1fr_520px]">
      <section className="hidden flex-col justify-between bg-slate-950 p-12 text-white lg:flex">
        <div className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-violet-600 text-xl font-bold">E</div>
          <span className="text-lg font-semibold">EduConnect</span>
        </div>
        <div className="max-w-xl">
          <p className="mb-5 text-sm font-medium text-violet-300">Gestao academica moderna</p>
          <h1 className="text-5xl font-bold leading-tight tracking-tight">Tudo que sua escola precisa em um só lugar.</h1>
          <p className="mt-6 max-w-md text-base leading-7 text-slate-400">Gerencie alunos, professores, disciplinas, frequencia e resultados com simplicidade.</p>
        </div>
        <p className="text-sm text-slate-500">EduConnect © 2026</p>
      </section>
      <section className="flex items-center justify-center px-6 py-12">
        <div className="w-full max-w-sm">
          <div className="mb-9 lg:hidden">
            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-violet-600 text-xl font-bold text-white">E</div>
          </div>
          <p className="mb-2 text-sm font-semibold text-violet-600">Bem-vindo</p>
          <h1 className="text-3xl font-bold tracking-tight text-slate-900">Acesse sua conta</h1>
          <p className="mt-2 text-sm text-slate-500">Informe suas credenciais para continuar.</p>
          {message && <p className="mt-5 rounded-xl border border-violet-100 bg-violet-50 px-4 py-3 text-sm text-violet-800">{message}</p>}
          <form onSubmit={login} className="mt-8 space-y-5">
            <label className="block text-sm font-medium text-slate-700">
              Nome do administrador inicial
              <input value={name} onChange={(event) => setName(event.target.value)} placeholder="Opcional" className="mt-2 w-full rounded-xl border border-slate-200 bg-white px-4 py-3 outline-none transition focus:border-violet-400 focus:ring-4 focus:ring-violet-100" />
            </label>
            <label className="block text-sm font-medium text-slate-700">
              Email
              <input type="email" required value={email} onChange={(event) => setEmail(event.target.value)} placeholder="voce@escola.com" className="mt-2 w-full rounded-xl border border-slate-200 bg-white px-4 py-3 outline-none transition focus:border-violet-400 focus:ring-4 focus:ring-violet-100" />
            </label>
            <label className="block text-sm font-medium text-slate-700">
              Senha
              <input type="password" required minLength={8} value={password} onChange={(event) => setPassword(event.target.value)} placeholder="Sua senha" className="mt-2 w-full rounded-xl border border-slate-200 bg-white px-4 py-3 outline-none transition focus:border-violet-400 focus:ring-4 focus:ring-violet-100" />
            </label>
            <button type="submit" disabled={loading} className="w-full rounded-xl bg-violet-600 px-4 py-3.5 text-sm font-semibold text-white shadow-lg shadow-violet-200 transition hover:bg-violet-700 disabled:opacity-60">
              {loading ? "Entrando..." : "Entrar"}
            </button>
            <button type="button" onClick={bootstrap} disabled={loading} className="w-full rounded-xl border border-slate-200 bg-white px-4 py-3 text-sm font-medium text-slate-600 transition hover:border-violet-200 hover:bg-violet-50 hover:text-violet-700 disabled:opacity-60">
              Criar administrador inicial
            </button>
          </form>
        </div>
      </section>
    </main>
  );
}
