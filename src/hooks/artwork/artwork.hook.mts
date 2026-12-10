import { useEffect, useState } from "preact/hooks";
import type { Artwork, ArtworkSource } from "./manager/manager.types.mts";
import { ArtworkManager } from "./manager/manager.mts";
import { Timer } from "./timer/timer.mts";
import { UrlParams } from "./url-params/url-params.mts";

const DEFAULT_REFRESH_DURATION = 20 * 60 * 1000;
const DEFAULT_WARN_DURATION = 2 * 60 * 1000;

export function useRandomArtwork() {
  const [artwork, setArtwork] = useState<Artwork>({ type: "loading" });

  const fetchArt = async (source: ArtworkSource | undefined) => {
    return ArtworkManager.fetch({ source })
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
    ArtworkManager.setDefaults({
      source: "placehold",
      qrCode: {
        enabled: true,
        scale: 1,
        margin: 10,
      },
    });
    const timer = new Timer({
      act: {
        duration: params.refreshDuration ?? DEFAULT_REFRESH_DURATION,
        callback: () => fetchArt(params.source),
      },
      warn: {
        duration: params.warnDuration ?? DEFAULT_WARN_DURATION,
        callback: setWarn,
      },
    });
    timer.start();
    return () => timer.stop();
  }, []);

  return artwork;
}
