import { SERVER_URL } from "../../constants.mts";

export const fetcher = (path: string) => {
  const url = new URL(path, SERVER_URL);

  return fetch(url).then((res) => {
    if (!res.ok) throw new Error("Request failed");
    return res.json();
  });
};
