import QRCode from "qrcode";
import type {
  ArtworkFetcher,
  ArtworkFetcherEnriched,
  ArtworkFetchParams,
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

  private static async preloadBlob(src: string): Promise<Blob> {
    const response = await fetch(src, {});
    const blob = await response.blob();

    // Store `blob` in IndexedDB

    return blob;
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

  private static makeDateString(dates: ArtworkDetails["dates"]) {
    if (dates === undefined) return;
    return [dates.start, dates.end && dates.end !== dates.start && dates.end]
      .filter((v) => !!v)
      .join("-");
  }

  static enrichCallback(
    fetcher: ArtworkFetcher,
    params: ArtworkFetchParams,
  ): ArtworkFetcherEnriched {
    return async () => {
      const fetched = await fetcher();
      const [preloaded, qrCode] = await Promise.all([
        // this.preloadBlob(fetched.url),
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
