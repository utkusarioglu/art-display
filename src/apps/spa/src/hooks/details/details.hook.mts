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
            artworkId: res.artwork__artwork_id,
            imageUrl: res.artwork__url,
            artist: res.artist__full_name,
            title: res.artwork__title,
            origin: res.artwork__creation_location,
            currentLocation: res.artwork__current_location,
            description: res.artwork__description,
            startDate: res.artwork__start_date,
            completionDate: res.artwork__completion_date,
            // imageId: res.image_id,
            // sourceUrl: res.artwork__source_meta__source_page_url,
            extname: res.artwork__object__extname,
            height: +res.artwork__height,
            width: +res.artwork__width,
            objectId: res.artwork__object__object_id,
            objectKey: res.artwork__object__object_key, // TODO
            artType: res.artwork__art_type,
            sourceCode: res.artwork__source__source_code,
            contentType: res.artwork__object__content_type,
            dateStr: makeDateString(
              +res.artwork__start_date,
              +res.artwork__completion_date,
            ),
            aspectRatio:
              Math.round((+res.artwork__width / +res.artwork__height) * 100) /
              100,
            references: res.references.map(
              (
                // TODO you need api types
                // @ts-expect-error
                r,
              ) => ({
                // "reference__reference_type": "source_page",
                // "reference__reference_description": "Artwork source",
                // "reference__reference_url": "https://unsplash.com/photos/mCg0ZgD7BgU",
                type: r.reference__reference_type,
                description: r.reference__reference_description,
                url: r.reference__reference_url,
              }),
            ),
            genres: JSON.parse(res.artwork__genres__normalized_names_json).map(
              // @ts-expect-error
              ({ genre_id, normalized_name }) => ({
                genreId: genre_id,
                name: normalized_name,
              }),
            ),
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
