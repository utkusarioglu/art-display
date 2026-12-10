import type { ArtworkDetails } from "./source.types.mts";

interface ArtworkLoading {
  type: "loading";
}

interface ArtworkLoaded {
  type: "resolved";
  artwork: ArtworkDetailsEnriched;
  timeWarning: boolean;
}

interface ArtworkFailed {
  type: "failed";
  error: Error;
}

export type Artwork = ArtworkLoaded | ArtworkLoading | ArtworkFailed;

export type ArtworkDetailsEnriched = ArtworkDetails & {
  img: HTMLImageElement;
  qrCode: string | null;
  naturalWidth: number;
  naturalHeight: number;
  dateString: string | undefined;
};

export type ArtworkFetcher = () => Promise<ArtworkDetails>;

export type ArtworkFetcherEnriched = () => Promise<ArtworkDetailsEnriched>;

export type ArtworkSource = "placehold" | "picsum" | "artSearch";

export interface ArtworkFetchParams {
  source: ArtworkSource;
  qrCode: ArtworkFetchQrCodeParams;
}

export interface ArtworkFetchQrCodeParams {
  enabled: boolean;
  size: number;
  margin: number;
}
