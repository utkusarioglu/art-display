import { useState, useEffect } from "preact/hooks";

export interface ArtworkDetails {
  id: string;
  title: string;
  url: string;
  infoUrl: string;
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

export interface UseArtworkDetailsFail {
  type: "fail";
  code: "noId";
}

export type UseArtworkDetailsReturn =
  | UseArtworkDetailsResolved
  | UseArtworkDetailsFail;

const FETCH_URL = "http://localhost:5000/api/art/details";

export function useArtworkDetails(id: string | undefined) {
  const [details, setDetails] = useState<UseArtworkDetailsReturn | null>(null);

  useEffect(() => {
    if (!id) {
      setDetails({
        type: "fail",
        code: "noId",
      });
      return;
    }
    const url = new URL(FETCH_URL);
    url.searchParams.append("id", id);
    fetch(url)
      .then((d) => d.json())
      .then((artwork) =>
        setDetails({
          type: "artwork",
          artwork,
        }),
      )
      .catch(console.log);
  }, [id]);

  return details;
}
