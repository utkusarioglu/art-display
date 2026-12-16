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
    url: string,
    params: ArtworkFetchQrCodeParams,
  ): Promise<string | null> {
    const dataUrl = await QRCode.toDataURL(url, {
      scale: params.scale,
      margin: params.margin,
      errorCorrectionLevel: "H",
    });

    return dataUrl;
  }

  private static makeDateString({
    startDate: start,
    completionDate: end,
  }: ArtworkDetails) {
    return [start, end && end !== start && end].filter((v) => !!v).join("-");
  }

  static enrichCallback(
    fetcher: ArtworkFetcher,
    params: ArtworkManagerDefaults,
  ): ArtworkFetcherEnriched {
    return async () => {
      const fetched = await fetcher();
      const [preloaded, qrCode] = await Promise.all([
        this.preloadImage(fetched.imageUrl),
        this.generateQrCode(fetched.detailsUrl, params.qrCode),
      ]);
      const dateString = this.makeDateString(fetched);

      return {
        ...fetched,
        qrCode,
        dateString,
        preloaded,
      };
    };
  }
}
