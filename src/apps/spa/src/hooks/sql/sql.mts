import useSwr from "swr";
import { useSearch } from "wouter-preact";

interface SqlExample {
  title: string;
  href: string;
}

export function useSqlExamples() {
  return useSwr<SqlExample[]>("/api/sql");
}

export function useSqlQuery() {
  const search = useSearch();
  return useSwr<any>(`/api/sql/query?${search}`, null, {
    revalidateOnMount: true,
    dedupingInterval: 0,
  });
}
