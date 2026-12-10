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

export interface ArtworkDetails {
  url: string;
  artist: string;
  title: string;
  origin: string;
  description: string;
  dates: {
    start: number;
    end: number;
  };
  request: {
    params: Record<string, any> | null;
    url: URL;
    response: Response;
  };
}

export type ArtworkDetailsEnriched = ArtworkDetails & {
  img: HTMLImageElement;
  qrCode: string;
  naturalWidth: number;
  naturalHeight: number;
};

export type ArtworkFetcher = () => Promise<ArtworkDetails>;

export type ArtworkFetcherEnriched = () => Promise<ArtworkDetailsEnriched>;

export type ArtworkSource = "placehold" | "picsum" | "art-search";
