import type { FC } from "preact/compat";
import type { ArtworkDetailsEnriched } from "../../hooks/artwork/manager/manager.types.mts";
import style from "./artwork-display.module.css";

interface ArtworkDisplayProps {
  artwork: ArtworkDetailsEnriched & { dateString: string };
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
    <div className={[style.contentContainer, style.topContainer].join(" ")}>
      <h1>{title}</h1> <h2>{dateString}</h2>
    </div>
    <div className={[style.contentContainer, style.bottomContainer].join(" ")}>
      <h1 class="artist">{artist}</h1>
    </div>
    <img className={style.qrCode} src={qrCode} />
  </>
);
