import { useState, useEffect } from "preact/hooks";
import { SERVER_URL } from "../../constants.mts";

export interface ArtworkDetails {
  id: string;
  title: string;
  url: string;
  sourceUrl: string;
  artist: string;
  dates: {
    start: number;
    end: number;
  };
  origin: number;
  description: string;
}

export interface UseArtworkDetailsResolved {
  type: "artwork";
  artwork: ArtworkDetails;
}

export interface UseArtworkDetailsError {
  type: "error";
  error: any;
}

export type UseArtworkDetailsReturn =
  | UseArtworkDetailsResolved
  | UseArtworkDetailsError;

// const SERVER_URL = "http://localhost:5000/api/art/details";

export function useArtworkDetails(id: string | undefined) {
  const [details, setDetails] = useState<UseArtworkDetailsReturn | null>(null);

  useEffect(() => {
    if (!id) {
      setDetails({
        type: "error",
        error: new Error("No Image id"),
      });
      return;
    }
    const url = new URL(SERVER_URL);
    url.pathname = "/api/art/details";
    url.searchParams.append("id", id);
    fetch(url)
      .then((d) => d.json())
      .then((artwork) =>
        setDetails({
          type: "artwork",
          artwork,
        }),
      )
      .catch((error) => {
        setDetails({
          type: "error",
          error,
        });
      });
  }, [id]);

  return details;
}
