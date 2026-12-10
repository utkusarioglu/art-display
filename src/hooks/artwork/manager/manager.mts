import { SourceEnricher } from "./enrich.mts";
import type {
  ArtworkDetailsEnriched,
  ArtworkFetcher,
  ArtworkFetcherEnriched,
  ArtworkManagerDefaults,
  ArtworkManagerFetchParams,
  ArtworkSource,
} from "./manager.types.mts";
import { SOURCES } from "./sources.mts";

export class ArtworkManager {
  private static defaults: ArtworkManagerDefaults;

  private static getVendor(source: ArtworkSource): ArtworkFetcher {
    const s = SOURCES[source];
    if (!s) throw new Error(`No such source: ${source}`);
    return s;
  }

  static setDefaults(params: ArtworkManagerDefaults) {
    this.defaults = params;
  }

  private static get(
    source: ArtworkSource | undefined,
  ): ArtworkFetcherEnriched {
    const fetcher = this.getVendor(source || this.defaults.source);
    return SourceEnricher.enrichCallback(fetcher, this.defaults);
  }

  static fetch(
    params?: ArtworkManagerFetchParams,
  ): Promise<ArtworkDetailsEnriched> {
    return this.get(params?.source)();
  }
}
