import { useEffect, useState } from "preact/hooks";
import type { Artwork, ArtworkSource } from "./manager/manager.types.mts";
import { ArtworkManager } from "./manager/manager.mts";
import { Timer } from "./timer/timer.mts";
import { UrlParams } from "./url-params/url-params.mts";

export function useRandomArtwork() {
  const [artwork, setArtwork] = useState<Artwork>({ type: "loading" });

  const fetchArt = async (source: ArtworkSource) => {
    const fetcher = ArtworkManager.get({
      source,
      qrCode: {
        enabled: true,
        size: 60,
        margin: 1,
      },
    });
    return fetcher()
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

  const setWarn = () => {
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
  };

  useEffect(() => {
    const params = UrlParams.parse();
    const timer = new Timer({
      act: {
        duration: params.refreshDuration,
        callback: () => fetchArt(params.source),
      },
      warn: {
        duration: params.warnDuration,
        callback: setWarn,
      },
    });
    timer.start();
    return () => timer.stop();
  }, []);

  return artwork;
}
