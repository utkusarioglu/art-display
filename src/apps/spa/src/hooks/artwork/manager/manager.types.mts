import type { ArtworkRandom } from "./source.types.mts";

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

export type ArtworkDetailsEnriched = ArtworkRandom & {
  qrCode: string | null;
  dateString: string | undefined;
  preloaded: HTMLImageElement;
};

export type ArtworkFetcher = () => Promise<ArtworkRandom>;

export type ArtworkFetcherEnriched = () => Promise<ArtworkDetailsEnriched>;

export type ArtworkSource = "backend";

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
