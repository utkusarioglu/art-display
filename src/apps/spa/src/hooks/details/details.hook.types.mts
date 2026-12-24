export interface ArtworkDetailsSchema {
  imageUrl: string;
  artist: string;
  title: string;
  origin: string;
  currentLocation: string;
  description: string;
  startDate: number;
  completionDate: number;
  // imageId: string;
  extname: string;
  sourceUrl: string;
  height: number;
  width: number;
  objectId: string;
  objectKey: string;
  artType: string;
  sourceCode: string;
  raw: any;
}

export interface ArtworkDetailsDerived {
  dateStr: string;
  aspectRatio: number;
}

export interface UseArtworkDetailsResolved {
  type: "artwork";
  artwork: ArtworkDetailsSchema & ArtworkDetailsDerived;
}

export interface UseArtworkDetailsError {
  type: "error";
  error: any;
}

export type UseArtworkDetailsReturn =
  | UseArtworkDetailsResolved
  | UseArtworkDetailsError;
