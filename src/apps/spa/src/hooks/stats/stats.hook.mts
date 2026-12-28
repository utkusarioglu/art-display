import useSwr from "swr";

export function useStats() {
  return useSwr("/api/stats");
}
