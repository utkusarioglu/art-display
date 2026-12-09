import { useEffect, useState } from "preact/hooks";
import type { Artwork, ArtworkSource } from "./artwork.hook.types.mts";
import { getFetcher } from "./fetcher.mts";

const DEFAULT_REFRESH_DURATION = 20 * 60 * 1000;
const DEFAULT_WARN_DURATION = 1 * 60 * 1000;
const UNIT_CONVERTER = 60 * 1000;

function parseParams() {
  const params = new URLSearchParams(window.location.search);
  const source = (params.get("source") ?? "placehold") as ArtworkSource;

  const refreshDuration =
    +params.get("refresh")! * UNIT_CONVERTER || DEFAULT_REFRESH_DURATION;

  const warnDuration =
    +params.get("warn")! * UNIT_CONVERTER || DEFAULT_WARN_DURATION;

  return { source, refreshDuration, warnDuration };
}

export function useRandomArtwork() {
  const [artwork, setArtwork] = useState<Artwork>({ type: "loading" });

  const setWarning = (dur: number): number => {
    return setTimeout(() => {
      setArtwork((a) => {
        if (a.type === "resolved") {
          return {
            ...a,
            timeWarning: true,
          };
        } else {
          return a;
        }
      });
    }, dur);
  };

  function timeFetch(source: ArtworkSource, art: number, warn: number) {
    let warnTimeout: number | undefined;
    let fetchInterval: number | undefined;

    warnTimeout = setWarning(art - warn);
    if (!fetchInterval) fetchArt(source);

    fetchInterval = setInterval(() => {
      console.log("fetch interval");
      if (warnTimeout) clearTimeout(warnTimeout);
      warnTimeout = setWarning(art - warn);
      fetchArt(source);
    }, art);

    const cancelFetch = () => {
      clearTimeout(warnTimeout);
      clearInterval(fetchInterval);
    };

    return { cancelFetch };
  }

  const fetchArt = (source: ArtworkSource) => {
    getFetcher(source)()
      .then((artwork) =>
        setArtwork({
          type: "resolved",
          artwork,
          timeWarning: false,
        }),
      )
      .catch((e) =>
        setArtwork({
          type: "failed",
          error: e,
        }),
      );
  };

  useEffect(() => {
    const { source, refreshDuration, warnDuration } = parseParams();
    const { cancelFetch } = timeFetch(source, refreshDuration, warnDuration);
    return cancelFetch;
  }, []);

  return artwork;
}
