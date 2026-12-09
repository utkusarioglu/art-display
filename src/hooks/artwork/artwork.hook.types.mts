interface ArtworkLoading {
  type: "loading";
}

interface ArtworkLoaded {
  type: "resolved";
  artwork: ArtworkDetails;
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

export type ArtworkFetcher = () => Promise<ArtworkDetails>;

export type ArtworkSource = "placehold" | "picsum" | "art-search";
