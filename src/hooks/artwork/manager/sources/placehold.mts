import type { ArtworkDetails } from "../source.types.mts";

export function placehold(): Promise<ArtworkDetails> {
  const resolution = "1920x1080";
  const url = `https://placehold.co/${resolution}`;

  return new Promise<ArtworkDetails>((resolve) => {
    setTimeout(() => {
      return resolve({
        url,
        artist: "Placehold",
        title: resolution,
        origin: "somewhere",
        description: "none",
        infoUrl: "https://fdff.com",
        dates: {
          start: 1900,
          end: 1901,
        },
        request: {
          params: undefined,
          url: new URL(url),
          response: {} as Response,
        },
      });
    }, 1000);
  });
}
