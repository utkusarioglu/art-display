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
  qrCode: string | null;
  dateString: string | undefined;
  // blob: Blob;
  preloaded: HTMLImageElement;
};

export type ArtworkFetcher = () => Promise<ArtworkDetails>;

export type ArtworkFetcherEnriched = () => Promise<ArtworkDetailsEnriched>;

export type ArtworkSource =
  // | "placehold"
  // | "picsum"
  // | "artSearch"
  // | "canvas"
  "backend";
// | "wikiart";

export interface ArtworkManagerDefaults {
  source: ArtworkSource;
  qrCode: ArtworkFetchQrCodeParams;
}

export interface ArtworkFetchQrCodeParams {
  enabled: boolean;
  scale: number;
  margin: number;
}

export interface ArtworkManagerFetchParams {
  source?: ArtworkSource;
}
