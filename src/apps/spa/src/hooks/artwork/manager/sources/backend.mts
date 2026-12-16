import { SERVER_URL } from "../../../../constants.mts";
import type { ArtworkRandom } from "../source.types.mts";

export async function backend(): Promise<ArtworkRandom> {
  const url = new URL(SERVER_URL);
  url.pathname = "api/art/random";
  url.searchParams.append("screen-size", window.innerWidth + "");
  url.searchParams.append("screen-size", window.innerHeight + "");

  const response = await fetch(url, {
    headers: {
      "Content-Type": "application/json",
    },
  });
  const json = await response.json();
  const artwork = json;

  return {
    title: artwork.title,
    artist: artwork.artist,
    origin: artwork.origin,
    description: artwork.description,
    imageId: artwork.image_id,
    imageUrl: artwork.image_url,
    startDate: artwork.start_date,
    completionDate: artwork.completion_date,
    currentLocation: artwork.currentLocation,
    detailsUrl: artwork.details_url,
    width: artwork.width,
    height: artwork.height,
  };
}
