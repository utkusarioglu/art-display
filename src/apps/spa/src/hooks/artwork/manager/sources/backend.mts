import type { ArtworkDetails } from "../source.types.mts";

const SERVER_URL = import.meta.env.PROD
  ? window.location.origin
  : "http://localhost:5000";

export async function backend(): Promise<ArtworkDetails> {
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
  console.log({ artwork });

  return {
    title: undefined,
    artist: artwork.artist,
    origin: undefined,
    description: undefined,
    id: artwork.id,
    dates: undefined,
    url: artwork.url,
    detailsUrl: artwork.detailsUrl,
  };
}
