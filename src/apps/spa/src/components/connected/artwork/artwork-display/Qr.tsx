import { useEffect, useState, type FC } from "preact/compat";
import type { ArtworkDetailsEnriched } from "../../../../hooks/artwork/manager/manager.types.mts";
import style from "./qr.module.css";

type ArtworkDisplayQrProps = Pick<
  ArtworkDetailsEnriched,
  "qrCode" | "detailsUrl"
>;

const INSET = 15;

const POSITIONS = [
  {
    top: INSET,
    right: INSET,
  },
  {
    top: INSET,
    left: INSET,
  },
  {
    bottom: INSET,
    left: INSET,
  },
];

export const ArtworkDisplayQr: FC<ArtworkDisplayQrProps> = ({
  qrCode,
  detailsUrl,
}) => {
  const [posIndex, setPosIndex] = useState(-1);

  useEffect(() => {
    setPosIndex((i) => (i + 1) % POSITIONS.length);
  }, [qrCode]);

  if (qrCode === null) return null;
  const pos = POSITIONS[posIndex];

  return (
    <a href={detailsUrl} target="_blank">
      <img className={style.qrCode} style={pos} src={qrCode} />
    </a>
  );
};
