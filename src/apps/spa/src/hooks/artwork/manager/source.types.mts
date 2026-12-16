export interface ArtworkDetailsSchema {
  imageUrl: string;
  artist: string;
  title: string;
  origin: string;
  currentLocation: string;
  description: string;
  startDate: number;
  completionDate: number;
  imageId: string;
  detailsUrl: string;
}

type ArtworkDetailsSchemaRequired = "imageUrl" | "imageId" | "detailsUrl";

export type ArtworkDetails = Partial<
  Omit<ArtworkDetailsSchema, ArtworkDetailsSchemaRequired>
> &
  Pick<ArtworkDetailsSchema, ArtworkDetailsSchemaRequired>;
