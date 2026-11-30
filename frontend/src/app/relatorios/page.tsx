"use client";

import { useEffect, useState } from "react";
import { api } from "@/services/api";

type ReportColumn = { key: string; label: string };
type ReportData = { title: string; columns: ReportColumn[]; rows: Record<string, string | number>[] };

const reports = [
  { id: "alunos-matriculados", label: "Alunos matriculados", description: "Consulta todas as matriculas e seus dados." },
  { id: "alunos-por-turma", label: "Alunos por turma", description: "Quantidade de alunos ativos em cada turma." },
  { id: "notas-por-disciplina", label: "Notas por disciplina", description: "Avaliacoes, notas lancadas e medias." },
  { id: "frequencia", label: "Frequencia", description: "Presencas e ausencias de cada aluno." },
  { id: "desempenho-academico", label: "Desempenho academico", description: "Resumo da media geral e frequencia." },
];

const colors = ["#5a35d5", "#38a8df", "#8b6dea", "#12b3bb", "#f3bf36"];

function toNumber(value: string | number | undefined) {
  if (typeof value === "number") return value;
  if (!value) return 0;
  return Number(String(value).replace("%", "").replace(",", ".")) || 0;
}

function Donut({ value, label, color = "#5a35d5" }: { value: number; label: string; color?: string }) {
  const percentage = Math.max(0, Math.min(100, value));
  return (
    <div className="flex items-center gap-3">
      <div
        className="relative h-20 w-20 shrink-0 rounded-full"
        style={{ background: `conic-gradient(${color} ${percentage * 3.6}deg, #e8edf6 0deg)` }}
      >
        <div className="absolute inset-2 flex items-center justify-center rounded-full bg-white text-sm font-bold text-slate-700">
          {percentage.toFixed(1)}%
        </div>
      </div>
      <span className="text-xs font-medium text-slate-500">{label}</span>
    </div>
  );
}

export default function RelatoriosPage() {
  const [reportType, setReportType] = useState(reports[0].id);
  const [report, setReport] = useState<ReportData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [gradeFilter, setGradeFilter] = useState("Todas");
  const [periodFilter, setPeriodFilter] = useState("Todos");

  useEffect(() => {
    setLoading(true);
    setError("");
    setGradeFilter("Todas");
    setPeriodFilter("Todos");
    api.get<ReportData>(`/api/relatorios/${reportType}`)
      .then(setReport)
      .catch((err) => setError(err instanceof Error ? err.message : "Erro ao gerar relatorio"))
      .finally(() => setLoading(false));
  }, [reportType]);

  function exportCsv() {
    if (!report) return;
    const header = report.columns.map((column) => `"${column.label}"`).join(",");
    const rows = filteredRows.map((row) =>
      report.columns.map((column) => `"${String(row[column.key] ?? "").replace(/"/g, '""')}"`).join(","),
    );
    const csv = [header, ...rows].join("\n");
    const blob = new Blob(["\uFEFF", csv], { type: "text/csv;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = `${reportType}.csv`;
    link.click();
    URL.revokeObjectURL(url);
  }

  const gradeOptions = report
    ? ["Todas", ...Array.from(new Set(report.rows.map((row) => String(row.serie || row.turma || "")).filter(Boolean)))]
    : ["Todas"];
  const periodOptions = report
    ? ["Todos", ...Array.from(new Set(report.rows.map((row) => String(row.periodo || "")).filter(Boolean)))]
    : ["Todos"];

  const filteredRows = (report?.rows || []).filter((row) => {
    const gradeValue = String(row.serie || row.turma || "");
    const periodValue = String(row.periodo || "");
    return (gradeFilter === "Todas" || gradeValue === gradeFilter)
      && (periodFilter === "Todos" || periodValue === periodFilter);
  });

  const numericValues = filteredRows.map((row) =>
    toNumber(row.media ?? row.percentual ?? row.matriculados),
  );
  const average = numericValues.length
    ? numericValues.reduce((sum, value) => sum + value, 0) / numericValues.length
    : 0;
  const largestValue = Math.max(...numericValues, 1);

  return (
    <section className="space-y-5">
      <div>
        <h2 className="text-2xl font-bold text-slate-800">Relatorios academicos</h2>
        <p className="mt-1 text-sm text-slate-500">Painel de acompanhamento com dados cadastrados no sistema.</p>
      </div>

      <div className="grid grid-cols-2 gap-2 md:grid-cols-5">
        {reports.map((item) => (
          <button
            key={item.id}
            type="button"
            onClick={() => setReportType(item.id)}
            className={`min-h-20 rounded-xl border px-3 py-3 text-left shadow-sm transition ${
              reportType === item.id
                ? "border-violet-500 bg-violet-50 ring-2 ring-violet-100"
                : "border-gray-200 bg-white hover:border-blue-300"
            }`}
          >
            <h3 className="text-xs font-semibold text-slate-800 md:text-sm">{item.label}</h3>
          </button>
        ))}
      </div>

      {loading ? (
        <div className="rounded-2xl border border-slate-200 bg-white p-10 text-center text-sm text-slate-500">Gerando relatorio...</div>
      ) : error ? (
        <div className="rounded-2xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>
      ) : report ? (
        <>
          <div className="grid gap-4 xl:grid-cols-[minmax(0,1fr)_320px]">
            <div className="space-y-4">
              <div className="grid gap-3 md:grid-cols-[220px_220px_minmax(0,1fr)]">
                <label className="rounded-xl border border-slate-200 bg-white px-4 py-3 text-xs text-slate-500 shadow-sm">
                  Turma
                  <select
                    value={gradeFilter}
                    onChange={(event) => setGradeFilter(event.target.value)}
                    className="mt-2 w-full bg-transparent text-sm text-slate-700 outline-none"
                  >
                    {gradeOptions.map((option) => <option key={option}>{option}</option>)}
                  </select>
                </label>
                <label className="rounded-xl border border-slate-200 bg-white px-4 py-3 text-xs text-slate-500 shadow-sm">
                  Periodo letivo
                  <select
                    value={periodFilter}
                    onChange={(event) => setPeriodFilter(event.target.value)}
                    className="mt-2 w-full bg-transparent text-sm text-slate-700 outline-none"
                  >
                    {periodOptions.map((option) => <option key={option}>{option}</option>)}
                  </select>
                </label>
                <div className="grid grid-cols-3 gap-3">
                  <article className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
                    <p className="text-xs text-slate-500">Registros</p>
                    <p className="mt-2 text-2xl font-bold text-slate-800">{filteredRows.length}</p>
                  </article>
                  <article className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
                    <p className="text-xs text-slate-500">Media geral</p>
                    <p className="mt-2 text-2xl font-bold text-violet-600">{average.toFixed(1)}%</p>
                  </article>
                  <article className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
                    <p className="text-xs text-slate-500">Tipo</p>
                    <p className="mt-2 truncate text-sm font-bold text-slate-800">{report.title}</p>
                  </article>
                </div>
              </div>

              <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
                <div className="mb-5 flex items-center justify-between">
                  <h3 className="font-semibold text-slate-800">{report.title}</h3>
                  <button
                    type="button"
                    onClick={exportCsv}
                    disabled={filteredRows.length === 0}
                    className="rounded-lg border border-violet-200 px-3 py-2 text-xs font-semibold text-violet-700 disabled:opacity-40"
                  >
                    Exportar CSV
                  </button>
                </div>

                {filteredRows.length === 0 ? (
                  <p className="py-12 text-center text-sm text-slate-500">Nenhum dado encontrado com os filtros selecionados.</p>
                ) : (
                  <div className="space-y-4">
                    {filteredRows.slice(0, 8).map((row, index) => {
                      const name = String(row.aluno || row.disciplina || row.turma || row.label || `Item ${index + 1}`);
                      const value = numericValues[index] || 0;
                      return (
                        <div key={`${name}-${index}`} className="grid grid-cols-[130px_minmax(0,1fr)_50px] items-center gap-3 text-xs">
                          <span className="truncate font-medium text-slate-600">{name}</span>
                          <div className="h-3 overflow-hidden rounded-full bg-slate-100">
                            <div
                              className="h-full rounded-full"
                              style={{
                                width: `${Math.max(4, (value / largestValue) * 100)}%`,
                                backgroundColor: colors[index % colors.length],
                              }}
                            />
                          </div>
                          <span className="text-right font-semibold text-slate-600">{value.toFixed(1)}</span>
                        </div>
                      );
                    })}
                  </div>
                )}
              </div>

              <div className="rounded-2xl border border-slate-200 bg-white shadow-sm">
                <div className="flex items-center justify-between border-b border-slate-100 px-5 py-4">
                  <h3 className="font-semibold text-slate-800">Dados detalhados</h3>
                  <span className="text-xs text-slate-400">{filteredRows.length} registros</span>
                </div>
                <div className="max-h-72 overflow-auto">
                  {filteredRows.length === 0 ? (
                    <p className="py-8 text-center text-sm text-slate-500">Nenhum dado encontrado.</p>
                  ) : (
                    <table className="w-full text-left text-sm">
                      <thead className="sticky top-0 bg-slate-50 text-xs uppercase text-slate-500">
                        <tr>
                          {report.columns.map((column) => <th key={column.key} className="px-4 py-3">{column.label}</th>)}
                        </tr>
                      </thead>
                      <tbody>
                        {filteredRows.map((row, index) => (
                          <tr key={index} className="border-t border-slate-100">
                            {report.columns.map((column) => (
                              <td key={column.key} className="px-4 py-3 text-slate-600">
                                {String(row[column.key] ?? "-")}
                              </td>
                            ))}
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  )}
                </div>
              </div>
            </div>

            <aside className="space-y-4">
              <div className="grid grid-cols-2 gap-3 rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
                <Donut value={average} label="Indicador geral" />
                <div className="flex items-center justify-center rounded-xl bg-violet-50 p-3">
                  <div className="text-center">
                    <p className="text-2xl font-bold text-violet-700">{filteredRows.length}</p>
                    <p className="mt-1 text-xs text-slate-500">Itens encontrados</p>
                  </div>
                </div>
              </div>

              <div className="rounded-2xl border border-slate-200 bg-white p-4 shadow-sm">
                <h3 className="font-semibold text-slate-800">Resumo do relatório</h3>
                <div className="mt-4 space-y-3">
                  {filteredRows.slice(0, 4).map((row, index) => {
                    const title = String(row.aluno || row.disciplina || row.turma || `Item ${index + 1}`);
                    const value = numericValues[index] || 0;
                    return (
                      <div key={`${title}-${index}`} className="flex items-center gap-3 rounded-xl bg-slate-50 p-3">
                        <div
                          className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full text-sm font-bold text-white"
                          style={{ backgroundColor: colors[index % colors.length] }}
                        >
                          {title.slice(0, 2).toUpperCase()}
                        </div>
                        <div className="min-w-0 flex-1">
                          <p className="truncate text-sm font-semibold text-slate-700">{title}</p>
                          <p className="mt-1 text-xs text-slate-400">Indicador: {value.toFixed(1)}</p>
                        </div>
                      </div>
                    );
                  })}
                  {filteredRows.length === 0 && <p className="text-sm text-slate-500">Sem dados para resumir.</p>}
                </div>
              </div>
            </aside>
          </div>
        </>
      ) : null}
    </section>
  );
}
