import { useEffect, type FC } from "preact/compat";
import type { ArtworkDetailsEnriched } from "../../../../hooks/artwork/manager/manager.types.mts";
import type { ArtworkRouteParams } from "../../../../hooks/artwork-route-params/artwork-route-params.types.mts";
import { ImageDisplay } from "../../../views/image-display/ImageDisplay";
import { ArtworkDetailsCard } from "./Card";
import { ArtworkDisplayQr } from "./Qr";

interface ArtworkDisplayProps extends ArtworkRouteParams {
  artwork: ArtworkDetailsEnriched;
}

export const ArtworkDisplay: FC<ArtworkDisplayProps> = ({
  artwork: {
    imageId,
    title,
    artist,
    dateString,
    preloaded,
    qrCode,
    detailsUrl,
  },
  display: { details, qr, background, cursor },
}) => {
  useEffect(() => {
    document.body.dispatchEvent(
      new MouseEvent("mousemove", {
        bubbles: true,
        clientX: 1000,
        clientY: 1000,
      }),
    );
  }, [imageId]);

  return (
    <>
      <ImageDisplay
        src={preloaded.src}
        backgroundEnabled={background}
        cursorDisabled={!cursor}
      />
      {details ? (
        <>
          <ArtworkDetailsCard
            artist={artist}
            title={title}
            dateString={dateString}
          />
        </>
      ) : null}
      {qr ? <ArtworkDisplayQr qrCode={qrCode} detailsUrl={detailsUrl} /> : null}
    </>
  );
};
