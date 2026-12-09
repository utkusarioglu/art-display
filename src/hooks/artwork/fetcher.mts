import type { ArtworkFetcher, ArtworkSource } from "./artwork.hook.types.mts";
import { placehold } from "./sources/placehold.mts";

export function getFetcher(source: ArtworkSource): ArtworkFetcher {
  switch (source) {
    case "placehold":
      return placehold;
    default:
      throw new Error("No such source");
  }
}
