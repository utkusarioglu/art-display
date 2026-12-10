export interface ArtworkDetailsSchema {
  url: string;
  artist: string;
  title: string;
  origin: string;
  description: string;
  infoUrl: string;
  dates: {
    start: number;
    end: number;
  };
  request: {
    params: Record<string, any> | undefined;
    url: URL;
    response: Response;
  };
}

type ArtworkDetailsSchemaRequired = "url";

export type ArtworkDetails = Partial<
  Omit<ArtworkDetailsSchema, ArtworkDetailsSchemaRequired>
> &
  Pick<ArtworkDetailsSchema, ArtworkDetailsSchemaRequired>;
