import type { FC } from "preact/compat";
import {
  useArtworkDetails,
  type UseArtworkDetailsResolved,
  type UseArtworkDetailsReturn,
} from "../../../hooks/details/details.hook.mts";
import style from "./details.module.css";
import { Frame } from "../../views/frame/Frame";

interface DetailsProps {
  id: string | undefined;
}

export const Details: FC<DetailsProps> = ({ id }) => {
  const details = useArtworkDetails(id);

  return (
    <div className={style.container}>
      <DetailsContent details={details} />
    </div>
  );
};

interface DetailsContentProps {
  details: UseArtworkDetailsReturn | null;
}

const DetailsContent: FC<DetailsContentProps> = ({ details }) => {
  if (!details) return null;

  switch (details.type) {
    case "error":
      return (
        <Frame
          type="error"
          detail={details.error.stack ?? details.error.toString()}
        />
      );
    case "artwork":
      return <DetailsArtwork {...details} />;
    default:
      return <div>Loading...</div>;
  }
};

const DetailsArtwork: FC<UseArtworkDetailsResolved> = ({ artwork }) => {
  return (
    <>
      <div
        className={style.image}
        style={{ backgroundImage: `url(${artwork.url})` }}
      />
      <h1 class={style.heading}>{artwork.title}</h1>
      <h2 class={style.heading}>{artwork.artist}</h2>
      <span class={style.heading}>
        {artwork.dates.start}-{artwork.dates.end}
      </span>
      <p className={style.description}>{artwork.description}</p>
      <a class={style.sourceLink} href={artwork.sourceUrl} target="_blank">
        Source ↗
      </a>
      {/* <pre>{JSON.stringify(artwork, null, 2)}</pre> */}
    </>
  );
};
