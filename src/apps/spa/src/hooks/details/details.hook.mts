import { useState, useEffect } from "preact/hooks";
import { SERVER_URL } from "../../constants.mts";

export interface ArtworkDetailsSchema {
  // id: string;
  // title: string;
  // url: string;
  // artist: string;
  // dates: {
  //   start: number;
  //   end: number;
  // };
  // origin: number;
  // description: string;
  imageUrl: string;
  artist: string;
  title: string;
  origin: string;
  currentLocation: string;
  description: string;
  startDate: number;
  completionDate: number;
  imageId: string;
  // detailsUrl: string;

  extname: string;
  sourceUrl: string;
  height: number;
  width: number;
  objectId: string;
  objectKey: string;
}

export interface UseArtworkDetailsResolved {
  type: "artwork";
  artwork: ArtworkDetailsSchema;
}

export interface UseArtworkDetailsError {
  type: "error";
  error: any;
}

export type UseArtworkDetailsReturn =
  | UseArtworkDetailsResolved
  | UseArtworkDetailsError;

export function useArtworkDetails(imageId: string | undefined) {
  const [details, setDetails] = useState<UseArtworkDetailsReturn | null>(null);

  useEffect(() => {
    if (!imageId) {
      setDetails({
        type: "error",
        error: new Error("No Image id"),
      });
      return;
    }
    const url = new URL(SERVER_URL);
    url.pathname = "/api/art/details";
    url.searchParams.append("image_id", imageId);
    fetch(url)
      .then((d) => d.json())
      .then((res) =>
        setDetails({
          type: "artwork",
          artwork: {
            imageUrl: res.image_url,
            artist: res.artist,
            title: res.title,
            origin: res.origin,
            currentLocation: res.current_location,
            description: res.description,
            startDate: res.start_date,
            completionDate: res.completion_date,
            imageId: res.image_id,
            sourceUrl: res.source_url,
            extname: res.extname,
            height: +res.height,
            width: +res.width,
            objectId: res.object_id,
            objectKey: res.object_key,
          },
        }),
      )
      .catch((error) => {
        setDetails({
          type: "error",
          error,
        });
      });
  }, [imageId]);

  return details;
}
