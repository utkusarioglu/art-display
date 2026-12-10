import QRCode from "qrcode";
import type {
  ArtworkFetcher,
  ArtworkFetcherEnriched,
  ArtworkFetchParams,
  ArtworkFetchQrCodeParams,
  ArtworkSource,
} from "./manager.types.mts";
import { SOURCES } from "./sources.mts";

export class ArtworkManager {
  private static async preloadImage(src: string): Promise<HTMLImageElement> {
    const img = new Image();
    img.src = src;
    await img.decode();
    return img;
  }

  private static async generateQrCode(
    url: string | undefined,
    params: ArtworkFetchQrCodeParams,
  ): Promise<string | null> {
    if (url === undefined || !params.enabled) {
      return Promise.resolve(null);
    }

    const dataUrl = await QRCode.toDataURL(url, {
      width: params.size,
      margin: params.margin,
      errorCorrectionLevel: "M",
    });

    return dataUrl;
  }

  private static enrichVendor(
    fetcher: ArtworkFetcher,
    params: ArtworkFetchParams,
  ): ArtworkFetcherEnriched {
    return async () => {
      const fetched = await fetcher();
      const img = await this.preloadImage(fetched.url);
      const qrCode = await this.generateQrCode(fetched.infoUrl, params.qrCode);
      const { dates } = fetched;
      const dateString =
        dates !== undefined
          ? [dates.start, dates.end && dates.end !== dates.start && dates.end]
              .filter((v) => !!v)
              .join("-")
          : undefined;
      return {
        ...fetched,
        img,
        qrCode,
        naturalHeight: img.naturalHeight,
        naturalWidth: img.naturalWidth,
        dateString,
      };
    };
  }

  private static getVendor(source: ArtworkSource): ArtworkFetcher {
    const s = SOURCES[source];
    if (!s) throw new Error(`No such source: ${source}`);
    return s;
  }

  static get(params: ArtworkFetchParams): ArtworkFetcherEnriched {
    return this.enrichVendor(this.getVendor(params.source), params);
  }
}
