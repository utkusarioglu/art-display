import useSwr from "swr";
import { SERVER_URL } from "../../constants.mts";

const url = new URL(SERVER_URL);
url.pathname = "api/app/log";

const fetcher = async (url: string): Promise<string> => {
  const response = await fetch(url);

  if (!response.ok) {
    throw new Error(`HTTP ${response.status}`);
  }

  return response.text();
};

export function useAppLog() {
  return useSwr<string>(url, fetcher);
}
