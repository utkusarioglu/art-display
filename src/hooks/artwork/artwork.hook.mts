import { useEffect, useState } from "preact/hooks";
import type { Artwork, ArtworkSource } from "./artwork.hook.types.mts";
import { getFetcher } from "./fetcher.mts";

export function useRandomArtwork() {
  const [artwork, setArtwork] = useState<Artwork>({ type: "loading" });

  useEffect(() => {
    const params = new URLSearchParams(window.location.search);
    const source = (params.get("source") ?? "placehold") as ArtworkSource;
    getFetcher(source)()
      .then((artwork) =>
        setArtwork({
          type: "resolved",
          artwork,
        }),
      )
      .catch((e) =>
        setArtwork({
          type: "failed",
          error: e,
        }),
      );
  }, []);

  return artwork;
}
