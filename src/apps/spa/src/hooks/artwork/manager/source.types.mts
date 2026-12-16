export interface ArtworkRandomSchema {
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
  width: number;
  height: number;
}

type ArtworkRandomSchemaRequired = "imageUrl" | "imageId" | "detailsUrl";

export type ArtworkRandom = Partial<
  Omit<ArtworkRandomSchema, ArtworkRandomSchemaRequired>
> &
  Pick<ArtworkRandomSchema, ArtworkRandomSchemaRequired>;
