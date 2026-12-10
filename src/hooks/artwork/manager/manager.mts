import QRCode from "qrcode";

import type {
  ArtworkDetails,
  ArtworkFetcher,
  ArtworkFetcherEnriched,
  ArtworkSource,
} from "./manager.types.mts";
import { artSearch } from "../sources/art-search.mts";
import { picsum } from "../sources/picsum.mts";
import { placehold } from "../sources/placehold.mts";

export class ArtworkManager {
  private static async preloadImage(src: string): Promise<HTMLImageElement> {
    const img = new Image();
    img.src = src;
    await img.decode();
    return img;
  }

  private static async generateQrCode(
    artwork: ArtworkDetails,
  ): Promise<string> {
    const dataUrl = await QRCode.toDataURL(artwork.url, {
      width: 70,
      margin: 2,
      errorCorrectionLevel: "M",
    });

    return dataUrl;
  }

  private static enrichVendor(fetcher: ArtworkFetcher): ArtworkFetcherEnriched {
    return async () => {
      const fetched = await fetcher();
      const img = await this.preloadImage(fetched.url);
      const qrCode = await this.generateQrCode(fetched);
      return {
        ...fetched,
        img,
        qrCode,
        naturalHeight: img.naturalHeight,
        naturalWidth: img.naturalWidth,
      };
    };
  }

  private static getVendor(source: ArtworkSource): ArtworkFetcher {
    switch (source) {
      case "placehold":
        return placehold;
      case "picsum":
        return picsum;
      case "art-search":
        return artSearch;
      default:
        throw new Error(`No such source: ${source}`);
    }
  }

  static get(source: ArtworkSource): ArtworkFetcherEnriched {
    return this.enrichVendor(this.getVendor(source));
  }
}

async function timeout() {
  return new Promise<void>((reject) => {
    setTimeout(() => {
      reject();
    }, 1000);
  });
}
