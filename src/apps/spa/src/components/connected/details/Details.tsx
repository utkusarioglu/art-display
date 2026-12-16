import type { FC } from "preact/compat";
import {
  useArtworkDetails,
  type UseArtworkDetailsResolved,
  type UseArtworkDetailsReturn,
} from "../../../hooks/details/details.hook.mts";
import style from "./details.module.css";
import { Frame } from "../../views/frame/Frame";

interface DetailsProps {
  imageId: string | undefined;
}

export const Details: FC<DetailsProps> = ({ imageId }) => {
  const details = useArtworkDetails(imageId);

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
        style={{ backgroundImage: `url(${artwork.imageUrl})` }}
      />
      <h1 class={style.heading}>{artwork.title}</h1>
      <h2 class={style.heading}>{artwork.artist}</h2>
      <span class={style.heading}>
        {artwork.startDate}-{artwork.completionDate}
      </span>
      <span class={style.heading}>{artwork.origin}</span>
      <span class={style.heading}>{artwork.currentLocation}</span>
      <p className={style.description}>{artwork.description}</p>
      <a class={style.sourceLink} href={artwork.sourceUrl} target="_blank">
        Source ↗
      </a>
      <pre className={style.pre}>{JSON.stringify(artwork, null, 2)}</pre>
    </>
  );
};
