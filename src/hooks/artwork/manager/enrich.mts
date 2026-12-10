import QRCode from "qrcode";
import type {
  ArtworkFetcher,
  ArtworkFetcherEnriched,
  ArtworkManagerDefaults,
  ArtworkFetchQrCodeParams,
} from "./manager.types.mts";
import type { ArtworkDetails } from "./source.types.mts";

export class SourceEnricher {
  private static async preloadImage(src: string): Promise<HTMLImageElement> {
    const img = new Image();
    img.src = src;
    await img.decode();

    // const response = await fetch(src);

    // console.log("status: ", response.status);
    // console.log("type:", response.type);
    // const blob = await response.blob();
    // console.log("blob:", blob);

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
      scale: params.scale,
      margin: params.margin,
      errorCorrectionLevel: "H",
    });

    return dataUrl;
  }

  private static makeDateString(dates: ArtworkDetails["dates"]) {
    if (dates === undefined) return;
    return [dates.start, dates.end && dates.end !== dates.start && dates.end]
      .filter((v) => !!v)
      .join("-");
  }

  static enrichCallback(
    fetcher: ArtworkFetcher,
    params: ArtworkManagerDefaults,
  ): ArtworkFetcherEnriched {
    return async () => {
      const fetched = await fetcher();
      const [preloaded, qrCode] = await Promise.all([
        this.preloadImage(fetched.url),
        this.generateQrCode(fetched.infoUrl, params.qrCode),
      ]);
      const dateString = this.makeDateString(fetched.dates);

      return {
        ...fetched,
        qrCode,
        dateString,
        preloaded,
      };
    };
  }
}
