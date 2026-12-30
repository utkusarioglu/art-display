export interface ArtworkDetailsSchema {
  artworkId: string;
  imageUrl: string;
  imageSourceOriginalUrl: string;
  artist: string;
  title: string;
  origin: string;
  currentLocation: string;
  description: string;
  startDate: number;
  completionDate: number;
  // imageId: string;
  extname: string;
  // sourceUrl: string;
  contentType: string;
  height: number;
  width: number;
  objectId: string;
  objectKey: string;
  artType: string;
  sourceCode: string;
  sourceFullName: string;
  raw: any;
  references: ArtworkDetailsSchemaReferences[];
  genres: ArtworkStringProp[];
  styles: ArtworkStringProp[];
  tags: ArtworkStringProp[];
  mediums: ArtworkStringProp[];
  venues: ArtworkStringProp[];
  artistBiography: string;
}

export interface ArtworkStringProp {
  genreId: string;
  name: string;
}

/*
      {
        "reference__reference_type": "source_page",
        "reference__reference_description": "Artwork source",
        "reference__reference_url": "https://unsplash.com/photos/mCg0ZgD7BgU",
        "reference__artwork_id": 1
      }
*/
export interface ArtworkDetailsSchemaReferences {
  type: string;
  description: string;
  url: string;
}

export interface ArtworkDetailsDerived {
  dateStr: string;
  aspectRatio: number;
}

export type ArtworkDetails = ArtworkDetailsSchema & ArtworkDetailsDerived;

export interface UseArtworkDetailsResolved {
  type: "artwork";
  artwork: ArtworkDetails;
}

export interface UseArtworkDetailsError {
  type: "error";
  error: any;
}

export type UseArtworkDetailsReturn =
  | UseArtworkDetailsResolved
  | UseArtworkDetailsError;
