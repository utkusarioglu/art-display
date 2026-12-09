import type { ArtworkFetcher, ArtworkSource } from "./artwork.hook.types.mts";
import { artSearch } from "./sources/art-search.mts";
import { picsum } from "./sources/picsum.mts";
import { placehold } from "./sources/placehold.mts";

export function getFetcher(source: ArtworkSource): ArtworkFetcher {
  switch (source) {
    case "placehold":
      return placehold;
    case "picsum":
      return picsum;
    case "art-search":
      return artSearch;
    default:
      throw new Error("No such source");
  }
}
