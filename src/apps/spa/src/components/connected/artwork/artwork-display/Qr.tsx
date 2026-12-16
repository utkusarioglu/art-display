import { type FC } from "preact/compat";
import type { ArtworkDetailsEnriched } from "../../../../hooks/artwork/manager/manager.types.mts";
import style from "./qr.module.css";

type ArtworkDisplayQrProps = Pick<
  ArtworkDetailsEnriched,
  "qrCode" | "detailsUrl"
>;

export const ArtworkDisplayQr: FC<ArtworkDisplayQrProps> = ({
  qrCode,
  detailsUrl,
}) =>
  qrCode !== null ? (
    <a href={detailsUrl} target="_blank">
      <img className={style.qrCode} src={qrCode} />
    </a>
  ) : null;
