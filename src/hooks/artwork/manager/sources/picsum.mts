import type { ArtworkDetails } from "../source.types.mts";

export async function picsum(): Promise<ArtworkDetails> {
  const url = new URL("https://picsum.photos/v2/list");
  url.searchParams.append("limit", "100");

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
  const index = Math.floor(response.length * Math.random());
  const artwork = response[index];

  try {
    return {
      request: {
        params: undefined,
        url,
        response,
      },
      title: undefined,
      artist: artwork.author,
      origin: undefined,
      description: undefined,
      infoUrl: "www.picsum.photos/catdog",
      dates: {
        start: 1900,
        end: 1901,
      },
      url: artwork.download_url,
    };
  } catch (e) {
    throw new Error("failed");
    // console.log(e, { url, response, index, artwork });
  }
}
