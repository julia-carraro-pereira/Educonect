"use client";

import { useEffect, useState } from "react";
import { api } from "@/services/api";

type DashboardData = {
  alunos: number;
  professores: number;
  turmas: number;
  matriculas_ativas: number;
};

const cardStyles = [
  { dot: "#6d5ce7", soft: "bg-violet-50", text: "text-violet-700" },
  { dot: "#38a8df", soft: "bg-sky-50", text: "text-sky-700" },
  { dot: "#12b3bb", soft: "bg-teal-50", text: "text-teal-700" },
  { dot: "#7c5ce7", soft: "bg-indigo-50", text: "text-indigo-700" },
];

export default function DashboardPage() {
  const [data, setData] = useState<DashboardData | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api.get<DashboardData>("/api/dashboard")
      .then(setData)
      .catch((err) => setError(err instanceof Error ? err.message : "Erro ao carregar indicadores"));
  }, []);

  const cards = data
    ? [
        ["Alunos ativos", data.alunos],
        ["Professores ativos", data.professores],
        ["Turmas", data.turmas],
        ["Matriculas ativas", data.matriculas_ativas],
      ]
    : [];

  const totalPeople = data ? data.alunos + data.professores : 0;
  const maxCardValue = data ? Math.max(data.alunos, data.professores, data.turmas, data.matriculas_ativas, 1) : 1;
  const academicDistribution = data
    ? [
        ["Alunos", data.alunos, "#6d5ce7"],
        ["Professores", data.professores, "#38a8df"],
        ["Turmas", data.turmas, "#12b3bb"],
        ["Matriculas", data.matriculas_ativas, "#9b87f5"],
      ]
    : [];

  return (
    <section className="space-y-5">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
        <p className="mb-1 text-xs font-semibold uppercase tracking-[0.16em] text-violet-600">Visao geral</p>
          <h2 className="text-2xl font-bold tracking-tight text-slate-900">Dashboard</h2>
        <p className="mt-1 text-sm text-slate-500">Indicadores principais da instituicao.</p>
        </div>
        <span className="rounded-full border border-slate-200 bg-white px-3 py-1.5 text-xs font-medium text-slate-500">
          Atualizado agora
        </span>
      </div>

      {error && <p className="rounded-2xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">{error}</p>}

      {!data && !error && (
        <div className="rounded-2xl border border-slate-200 bg-white p-10 text-center text-sm text-slate-500">
          Carregando indicadores...
        </div>
      )}

      {data && (
        <>
          <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
            {cards.map(([label, value], index) => (
              <article key={String(label)} className="rounded-2xl border border-slate-200/80 bg-white p-5 shadow-sm">
                <div className="flex items-start justify-between">
                  <p className="text-sm font-medium text-slate-500">{String(label)}</p>
                  <span
                    className="h-2.5 w-2.5 rounded-full"
                    style={{ backgroundColor: cardStyles[index].dot }}
                  />
                </div>
                <p className="mt-4 text-3xl font-bold tracking-tight text-slate-900">{String(value)}</p>
                <p className="mt-2 text-xs text-slate-400">Dados ativos no sistema</p>
              </article>
            ))}
          </div>

          <div className="grid gap-4 xl:grid-cols-[minmax(0,1fr)_340px]">
            <article className="rounded-2xl border border-slate-200/80 bg-white p-5 shadow-sm">
              <div className="mb-6 flex items-center justify-between">
                <div>
                  <h3 className="font-semibold text-slate-800">Indicadores academicos</h3>
                  <p className="mt-1 text-xs text-slate-400">Distribuicao atual dos registros</p>
                </div>
                <span className="rounded-lg bg-violet-50 px-3 py-1.5 text-xs font-semibold text-violet-700">Ano atual</span>
              </div>

              <div className="space-y-5">
                {academicDistribution.map(([label, value, color]) => (
                  <div key={String(label)} className="grid grid-cols-[100px_minmax(0,1fr)_50px] items-center gap-3">
                    <span className="text-xs font-medium text-slate-600">{String(label)}</span>
                    <div className="h-3 overflow-hidden rounded-full bg-slate-100">
                      <div
                        className="h-full rounded-full transition-all"
                        style={{
                          width: `${Math.max(4, (Number(value) / maxCardValue) * 100)}%`,
                          backgroundColor: String(color),
                        }}
                      />
                    </div>
                    <span className="text-right text-xs font-bold text-slate-600">{String(value)}</span>
                  </div>
                ))}
              </div>
            </article>

            <aside className="grid grid-cols-2 gap-3 rounded-2xl border border-slate-200/80 bg-white p-5 shadow-sm">
              <div className="flex items-center justify-center">
                <div
                  className="relative flex h-32 w-32 items-center justify-center rounded-full"
                  style={{
                    background: `conic-gradient(#6d5ce7 ${Math.min(360, (data.alunos / Math.max(totalPeople, 1)) * 360)}deg, #38a8df 0deg)`,
                  }}
                >
                  <div className="absolute inset-3 flex flex-col items-center justify-center rounded-full bg-white">
                    <span className="text-2xl font-bold text-slate-800">{totalPeople}</span>
                    <span className="mt-1 text-[11px] font-medium text-slate-400">Pessoas</span>
                  </div>
                </div>
              </div>
              <div className="flex flex-col justify-center space-y-4">
                <div>
                  <div className="flex items-center gap-2">
                    <span className="h-2.5 w-2.5 rounded-full bg-violet-500" />
                    <span className="text-xs text-slate-500">Alunos</span>
                  </div>
                  <p className="mt-1 text-xl font-bold text-slate-800">{data.alunos}</p>
                </div>
                <div>
                  <div className="flex items-center gap-2">
                    <span className="h-2.5 w-2.5 rounded-full bg-sky-500" />
                    <span className="text-xs text-slate-500">Professores</span>
                  </div>
                  <p className="mt-1 text-xl font-bold text-slate-800">{data.professores}</p>
                </div>
              </div>
            </aside>
          </div>

          <div className="grid gap-4 md:grid-cols-3">
            <article className="rounded-2xl border border-slate-200/80 bg-white p-5 shadow-sm">
              <p className="text-xs font-medium text-slate-400">Matriculas por turma</p>
              <p className="mt-3 text-2xl font-bold text-slate-800">
                {data.turmas ? (data.matriculas_ativas / data.turmas).toFixed(1) : "0"}
              </p>
              <p className="mt-1 text-xs text-slate-500">Media de alunos ativos</p>
            </article>
            <article className="rounded-2xl border border-slate-200/80 bg-white p-5 shadow-sm">
              <p className="text-xs font-medium text-slate-400">Corpo academico</p>
              <p className="mt-3 text-2xl font-bold text-slate-800">{totalPeople}</p>
              <p className="mt-1 text-xs text-slate-500">Alunos e professores ativos</p>
            </article>
            <article className="rounded-2xl border border-slate-200/80 bg-white p-5 shadow-sm">
              <p className="text-xs font-medium text-slate-400">Estrutura ativa</p>
              <p className="mt-3 text-2xl font-bold text-slate-800">{data.turmas}</p>
              <p className="mt-1 text-xs text-slate-500">Turmas cadastradas</p>
            </article>
          </div>
        </>
      )}
    </section>
  );
}
