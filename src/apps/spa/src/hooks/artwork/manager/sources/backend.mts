import type { ArtworkDetails } from "../source.types.mts";

export async function backend(): Promise<ArtworkDetails> {
  // const url = new URL(window.location.origin);
  const url = new URL("http://localhost:5000");
  url.pathname = "api/art/random";
  url.searchParams.append("screen-size", window.innerWidth + "");
  url.searchParams.append("screen-size", window.innerHeight + "");

  const response = await fetch(url, {
    headers: {
      "Content-Type": "application/json",
    },
  })
    .then((response) => {
      if (!response.ok) {
        throw new Error(`HTTP error! Status: ${response.status}`);
      }
      return response.json();
    })
    .catch((error) => {
      console.error("Fetch error", error);
    });
  const artwork = response;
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
