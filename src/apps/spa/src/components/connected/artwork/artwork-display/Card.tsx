import { type FC } from "preact/compat";
import type { ArtworkDetailsEnriched } from "../../../../hooks/artwork/manager/manager.types.mts";
import style from "./card.module.css";

type ArtworkDetailsCardProps = Pick<
  ArtworkDetailsEnriched,
  "artist" | "title" | "dateString"
>;

export const ArtworkDetailsCard: FC<ArtworkDetailsCardProps> = ({
  artist,
  title,
  dateString,
}) => {
  if (artist === undefined) return null;

  return (
    <div className={style.card}>
      {title !== undefined ? <h1 className={style.heading}>{title}</h1> : null}
      {artist !== undefined ? (
        <h2 className={style.heading}>{artist}</h2>
      ) : null}
      {dateString === undefined ? null : (
        <h2 className={style.heading}>{dateString}</h2>
      )}
    </div>
  );
};
