import type { ArtworkDetails } from "../manager/manager.types.mts";

const ART_TYPES = [
  "photograph",
  "painting",
  "digital_art",
  "sculpture",
  "drawing",
  "miniature",
];
const API_KEY = "d9168e0e57694e459c92207c7a63fb78";

export async function artSearch(): Promise<ArtworkDetails> {
  const params = {
    type: ART_TYPES[Math.floor(ART_TYPES.length * Math.random())],
    offset: "" + Math.round(Math.random() * 1000),
  };
  const url = new URL("https://api.artsearch.io/artworks");
  url.searchParams.append("type", params.type);
  url.searchParams.append("offset", params.offset);
  url.searchParams.append("number", "1");

  const response = await fetch(url, {
    method: "GET",
    headers: {
      "x-api-key": API_KEY,
    },
  })
    .then((response) => {
      if (!response.ok)
        throw new Error(`HTTP error! Status: ${response.status}`);
      return response.json();
    })
    .catch((error) => {
      console.error("Fetch error", error);
    });
  try {
    const artwork = response.artworks[0];
    return {
      request: {
        params,
        url,
        response,
      },
      title: artwork.title || "untitled",
      artist: artwork.author || "unknown",
      origin: artwork.origin || "unknown",
      description: artwork.description || "none",
      dates: {
        start: artwork.start_date,
        end: artwork.end_date,
      },
      url: artwork.image,
    };
  } catch (e) {
    throw new Error("failed");
    // console.log(e, { params, url, response });
  }
}
