import type { ArtworkSource } from "../manager/manager.types.mts";

const UNIT_CONVERTER = 60 * 1000;

export class UrlParams {
  static parse() {
    const params = new URLSearchParams(window.location.search);
    const source = params.get("source") as ArtworkSource | undefined;
    const paramRefresh = params.get("refresh");
    const paramWarn = params.get("warn");

    const refreshDuration =
      paramRefresh === null ? null : +paramRefresh * UNIT_CONVERTER;
    const warnDuration = paramWarn == null ? null : +paramWarn * UNIT_CONVERTER;

    return {
      source,
      refreshDuration,
      warnDuration,
    };
  }
}
