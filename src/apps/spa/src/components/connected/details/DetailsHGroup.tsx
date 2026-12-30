import { type FC } from "preact/compat";
import type { ArtworkDetails } from "../../../hooks/details/details.hook.types.mts";
import { Row } from "../../elems/row/Row";
import style from "./details-hgroup.module.css";

interface DetailsHGroupProps {
  artwork: ArtworkDetails;
}

export const DetailsHGroup: FC<DetailsHGroupProps> = ({ artwork }) => {
  return (
    <Row color="gray-1">
      <hgroup className={style.hgroup}>
        <h1 class={style.heading}>{artwork.title}</h1>
        <h2 class={style.heading}>{artwork.artist}</h2>
        <span class={style.heading}>{artwork.dateStr}</span>
        <span class={style.heading}>{artwork.artType}</span>
        <span class={style.heading}>
          {artwork.width}×{artwork.height} ({artwork.aspectRatio})
        </span>
      </hgroup>
    </Row>
  );
};
