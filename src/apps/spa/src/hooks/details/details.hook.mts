import { useState, useEffect } from "preact/hooks";
import { SERVER_URL } from "../../constants.mts";
import type { UseArtworkDetailsReturn } from "./details.hook.types.mts";
import { makeDateString } from "../../utility/date.mts";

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
            artType: res.art_type,
            sourceCode: res.source_code,
            dateStr: makeDateString(+res.start_date, +res.completion_date),
            aspectRatio: Math.round((res.width / res.height) * 100) / 100,
            raw: res,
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
