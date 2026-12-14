export interface ArtworkDetailsSchema {
  url: string;
  artist: string;
  title: string;
  origin: string;
  description: string;
  dates: {
    start: number;
    end: number;
  };
  id: string;
  detailsUrl: string;
}

type ArtworkDetailsSchemaRequired = "url" | "id" | "detailsUrl";

export type ArtworkDetails = Partial<
  Omit<ArtworkDetailsSchema, ArtworkDetailsSchemaRequired>
> &
  Pick<ArtworkDetailsSchema, ArtworkDetailsSchemaRequired>;
