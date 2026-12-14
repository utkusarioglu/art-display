import { useSearchParams } from "wouter-preact";
import type { ArtworkRouteParams } from "./artwork-route-params.types.mts";

export function useArtworkRouteParams(): ArtworkRouteParams {
  const [search] = useSearchParams();

  const isTrue = (param: string, defaultVal: any) => {
    const val = search.get(param);
    return !!val ? val === "true" : defaultVal;
  };

  return {
    display: {
      background: isTrue("background", true),
      qr: isTrue("qr", true),
      details: isTrue("details", false),
      cursor: isTrue("cursor", false),
    },
  };
}
