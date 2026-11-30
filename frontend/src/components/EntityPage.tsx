"use client";

import { FormEvent, useEffect, useMemo, useState } from "react";
import { useApiResource } from "@/hooks/useApiResource";
import { api } from "@/services/api";

export type Field = {
  name: string;
  label: string;
  type?: "text" | "number" | "date" | "select";
  optionsEndpoint?: string;
  optionLabel?: string;
};

type EntityPageProps = {
  title: string;
  endpoint: string;
  fields: Field[];
};

type RecordItem = Record<string, unknown> & { id: number };

export function EntityPage({ title, endpoint, fields }: EntityPageProps) {
  const { items, loading, error, reload } = useApiResource<RecordItem>(`/api/${endpoint}`);
  const [form, setForm] = useState<Record<string, string>>({});
  const [editing, setEditing] = useState<number | null>(null);
  const [message, setMessage] = useState("");
  const [search, setSearch] = useState("");
  const [options, setOptions] = useState<Record<string, RecordItem[]>>({});

  const endpoints = useMemo(
    () => Array.from(new Set(fields.map((field) => field.optionsEndpoint).filter((endpoint): endpoint is string => Boolean(endpoint)))),
    [fields],
  );
  const endpointsKey = endpoints.join(",");

  useEffect(() => {
    let active = true;

    Promise.all(
      endpoints.map(async (endpoint) => {
        const items = await api.get<RecordItem[]>(`/api/${endpoint}`);
        return [endpoint, items] as const;
      }),
    )
      .then((results) => {
        if (active) {
          setOptions(Object.fromEntries(results));
        }
      })
      .catch((err) => {
        if (active) {
          setMessage(err instanceof Error ? err.message : "Erro ao carregar opcoes.");
        }
      });

    return () => {
      active = false;
    };
  }, [endpointsKey]); // eslint-disable-line react-hooks/exhaustive-deps

  function displayValue(field: Field, item: RecordItem) {
    if (field.type !== "select" || !field.optionsEndpoint) {
      return item[field.name] == null ? "-" : String(item[field.name]);
    }

    const value = item[field.name];
    const option = options[field.optionsEndpoint]?.find((candidate) => String(candidate.id) === String(value));
    return option
      ? String(field.optionLabel ? option[field.optionLabel] ?? option.id : option.nome ?? option.id)
      : value == null ? "-" : String(value);
  }

  const visibleItems = useMemo(() => {
    const term = search.toLowerCase();
    return items.filter((item) =>
      Object.values(item).some((value) => String(value).toLowerCase().includes(term)),
    );
  }, [items, search]);

  function startEdit(item: RecordItem) {
    setEditing(item.id);
    const values: Record<string, string> = {};
    fields.forEach((field) => {
      values[field.name] = item[field.name] == null ? "" : String(item[field.name]);
    });
    setForm(values);
  }

  async function submit(event: FormEvent) {
      event.preventDefault();
      setMessage("");
      const payload: Record<string, unknown> = {};
      fields.forEach((field) => {
        const value = form[field.name];
        if (value !== undefined && value !== "") {
          payload[field.name] = field.type === "number" ? Number(value) : value;
        }
      });

      try {
        if (editing) {
          await api.patch(`/api/${endpoint}/${editing}`, payload);
          setMessage("Registro atualizado com sucesso.");
        } else {
          await api.post(`/api/${endpoint}`, payload);
          setMessage("Registro cadastrado com sucesso.");
        }
        setEditing(null);
        setForm({});
        await reload();
      } catch (err) {
        setMessage(err instanceof Error ? err.message : "Erro ao salvar o registro.");
      }
    }

    async function remove(itemId: number) {
      if (!window.confirm("Deseja realmente excluir este registro?")) return;
      try {
        await api.delete(`/api/${endpoint}/${itemId}`);
        setMessage("Registro excluido com sucesso.");
        await reload();
      } catch (err) {
        setMessage(err instanceof Error ? err.message : "Erro ao excluir o registro.");
      }
    }

    function cancelEdit() {
      setEditing(null);
      setForm({});
    }

    return (
      <section className="space-y-5">
        <div className="flex flex-wrap items-end justify-between gap-3">
          <div>
            <p className="mb-1 text-xs font-semibold uppercase tracking-[0.16em] text-violet-600">Cadastro</p>
            <h2 className="text-2xl font-bold tracking-tight text-slate-900">{title}</h2>
            <p className="mt-1 text-sm text-slate-500">Gerencie os registros de {title.toLowerCase()}.</p>
          </div>
          <span className="rounded-full border border-slate-200 bg-white px-3 py-1.5 text-xs font-medium text-slate-500">
            {visibleItems.length} registro(s)
          </span>
        </div>

        {message && (
          <div className="rounded-xl border border-violet-100 bg-violet-50 px-4 py-3 text-sm text-violet-800">
            {message}
          </div>
        )}

        <form onSubmit={submit} className="grid gap-4 rounded-2xl border border-slate-200/80 bg-white p-5 shadow-sm md:grid-cols-3">
          <div className="md:col-span-3">
            <h3 className="text-sm font-semibold text-slate-800">{editing ? "Editar registro" : "Novo registro"}</h3>
          </div>
          {fields.map((field) => (
            <label key={field.name} className="text-xs font-semibold text-slate-600">
              {field.label}
              {field.type === "select" ? (
                <select
                  value={form[field.name] || ""}
                  onChange={(event) => setForm((current) => ({ ...current, [field.name]: event.target.value }))}
                  className="mt-2 w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-3 text-sm text-slate-800 outline-none transition focus:border-violet-400 focus:bg-white focus:ring-4 focus:ring-violet-100"
                >
                  <option value="">Selecione...</option>
                  {(field.optionsEndpoint ? options[field.optionsEndpoint] || [] : []).map((option) => (
                    <option key={option.id} value={option.id}>
                      {String(field.optionLabel ? option[field.optionLabel] ?? option.id : option.nome ?? option.id)}
                    </option>
                  ))}
                </select>
              ) : (
                <input
                  type={field.type || "text"}
                  value={form[field.name] || ""}
                  onChange={(event) => setForm((current) => ({ ...current, [field.name]: event.target.value }))}
                  className="mt-2 w-full rounded-xl border border-slate-200 bg-slate-50 px-3.5 py-3 text-sm text-slate-800 outline-none transition focus:border-violet-400 focus:bg-white focus:ring-4 focus:ring-violet-100"
                />
              )}
            </label>
          ))}
          <div className="flex items-end gap-2 md:col-span-3">
            <button type="submit" className="rounded-xl bg-violet-600 px-4 py-3 text-sm font-semibold text-white shadow-lg shadow-violet-100 transition hover:bg-violet-700">
              {editing ? "Salvar alteracoes" : "Cadastrar"}
            </button>
            {editing && (
              <button type="button" onClick={cancelEdit} className="rounded-xl border border-slate-200 px-4 py-3 text-sm font-medium text-slate-600 transition hover:bg-slate-50">
                Cancelar
              </button>
            )}
          </div>
        </form>

        <div className="overflow-hidden rounded-2xl border border-slate-200/80 bg-white shadow-sm">
          <div className="border-b border-slate-100 p-4">
            <div className="relative max-w-sm">
              <span className="absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400">⌕</span>
            <input
              type="search"
              value={search}
              onChange={(event) => setSearch(event.target.value)}
              placeholder="Pesquisar..."
              className="w-full rounded-xl border border-slate-200 bg-slate-50 py-2.5 pl-9 pr-3 text-sm outline-none transition focus:border-violet-400 focus:bg-white focus:ring-4 focus:ring-violet-100"
            />
            </div>
          </div>

          {loading ? (
            <p className="py-12 text-center text-sm text-slate-500">Carregando registros...</p>
          ) : error ? (
            <p className="m-4 rounded-xl border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">{error}</p>
          ) : visibleItems.length === 0 ? (
            <p className="py-12 text-center text-sm text-slate-500">Nenhum registro encontrado.</p>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-left text-sm">
                <thead className="border-b border-slate-100 bg-slate-50/80 text-[11px] uppercase tracking-wide text-slate-500">
                  <tr>
                    {fields.map((field) => (
                      <th key={field.name} className="whitespace-nowrap px-4 py-3">{field.label}</th>
                    ))}
                    <th className="px-4 py-3">Acoes</th>
                  </tr>
                </thead>
                <tbody>
                  {visibleItems.map((item) => (
                    <tr key={item.id} className="border-b border-slate-100 transition last:border-0 hover:bg-slate-50/60">
                      {fields.map((field) => (
                        <td key={field.name} className="whitespace-nowrap px-4 py-3 text-slate-600">
                          {displayValue(field, item)}
                        </td>
                      ))}
                      <td className="px-4 py-3">
                        <div className="flex gap-3">
                          <button onClick={() => startEdit(item)} className="rounded-lg px-2 py-1 font-semibold text-violet-700 transition hover:bg-violet-50">Editar</button>
                          <button onClick={() => remove(item.id)} className="rounded-lg px-2 py-1 font-semibold text-red-600 transition hover:bg-red-50">Excluir</button>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </section>
    );
  }
