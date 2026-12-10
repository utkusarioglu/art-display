import type { FC } from "preact/compat";
import type { ArtworkDetailsEnriched } from "../../hooks/artwork/manager/manager.types.mts";
import style from "./artwork-display.module.css";

interface ArtworkDisplayProps {
  artwork: ArtworkDetailsEnriched;
}

export const ArtworkDisplay: FC<ArtworkDisplayProps> = ({
  artwork: { title, artist, dateString, img, qrCode },
}) => (
  <>
    <div
      className={style.background}
      style={{
        backgroundImage: `url(${img.src})`,
      }}
    ></div>
    <div
      className={style.foreground}
      style={{
        backgroundImage: `url(${img.src})`,
      }}
    ></div>
    <ArtworkDisplayTop title={title} dateString={dateString} />
    <ArtworkDisplayBottom artist={artist} />
    <ArtworkDisplayQr qrCode={qrCode} />
  </>
);

type ArtworkDisplayTopProps = Pick<
  ArtworkDisplayProps["artwork"],
  "title" | "dateString"
>;

const ArtworkDisplayTop: FC<ArtworkDisplayTopProps> = ({
  title,
  dateString,
}) =>
  title !== undefined && dateString !== undefined ? (
    <div className={[style.contentContainer, style.topContainer].join(" ")}>
      {title !== undefined ? <h1>{title}</h1> : null}{" "}
      {dateString !== undefined ? <h2>{dateString}</h2> : null}
    </div>
  ) : null;

type ArtworkDisplayBottomProps = Pick<ArtworkDisplayProps["artwork"], "artist">;

const ArtworkDisplayBottom: FC<ArtworkDisplayBottomProps> = ({ artist }) =>
  artist !== undefined ? (
    <div className={[style.contentContainer, style.bottomContainer].join(" ")}>
      <h1 class="artist">{artist}</h1>
    </div>
  ) : null;

type ArtworkDisplayQrProps = Pick<ArtworkDisplayProps["artwork"], "qrCode">;

const ArtworkDisplayQr: FC<ArtworkDisplayQrProps> = ({ qrCode }) =>
  qrCode !== null ? <img className={style.qrCode} src={qrCode} /> : null;
