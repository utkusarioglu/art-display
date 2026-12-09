import type { FC } from "preact/compat";
import type { ArtworkDetails } from "../../hooks/artwork/artwork.hook.types.mts";
import style from "./artwork-display.module.css";

interface ArtworkDisplayProps {
  artwork: ArtworkDetails & { dateString: string };
}

export const ArtworkDisplay: FC<ArtworkDisplayProps> = ({
  artwork: { url, title, artist, dateString },
}) => (
  <>
    <div
      className={style.background}
      style={{
        backgroundImage: `url(${url})`,
      }}
    ></div>
    <div
      className={style.foreground}
      style={{
        backgroundImage: `url(${url})`,
      }}
    ></div>
    <div className={[style.contentContainer, style.topContainer].join(" ")}>
      <h1>{title}</h1> <h2>{dateString}</h2>
    </div>
    <div className={[style.contentContainer, style.bottomContainer].join(" ")}>
      <h1 class="artist">{artist}</h1>
    </div>
    <div className={style.hideCursor}></div>
  </>
);
