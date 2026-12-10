import type { ArtworkSource } from "../manager/manager.types.mts";

const DEFAULT_REFRESH_DURATION = 20 * 60 * 1000;
const DEFAULT_WARN_DURATION = 2 * 60 * 1000;
const UNIT_CONVERTER = 60 * 1000;

export class UrlParams {
  static parse() {
    const params = new URLSearchParams(window.location.search);
    const source = (params.get("source") ?? "placehold") as ArtworkSource;

    const paramRefreshDuration = +params.get("refresh")! * UNIT_CONVERTER;
    const refreshDuration = paramRefreshDuration || DEFAULT_REFRESH_DURATION;

    const paramWarnDuration = +params.get("warn")! * UNIT_CONVERTER;
    const warnDuration = paramWarnDuration || DEFAULT_WARN_DURATION;

    return {
      source,
      refreshDuration,
      warnDuration,
    };
  }
}
