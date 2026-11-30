import type { Metadata } from "next";
import "./globals.css";
import { AdminShell } from "@/components/AdminShell";

export const metadata: Metadata = {
  title: "EduConnect",
  description: "Sistema de gestao escolar",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="pt-BR">
      <body className="bg-gray-100 text-gray-800">
        <AdminShell>{children}</AdminShell>
      </body>
    </html>
  );
}
