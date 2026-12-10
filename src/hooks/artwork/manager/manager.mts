import { SourceEnricher } from "./enrich.mts";
import type {
  ArtworkFetcher,
  ArtworkFetcherEnriched,
  ArtworkFetchParams,
  ArtworkSource,
} from "./manager.types.mts";
import { SOURCES } from "./sources.mts";

export class ArtworkManager {
  private static getVendor(source: ArtworkSource): ArtworkFetcher {
    const s = SOURCES[source];
    if (!s) throw new Error(`No such source: ${source}`);
    return s;
  }

  static get(params: ArtworkFetchParams): ArtworkFetcherEnriched {
    const fetcher = this.getVendor(params.source);
    return SourceEnricher.enrichCallback(fetcher, params);
  }
}
