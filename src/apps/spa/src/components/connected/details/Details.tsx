import type { FC } from "preact/compat";
import {
  useArtworkDetails,
  type UseArtworkDetailsFail,
  type UseArtworkDetailsResolved,
  type UseArtworkDetailsReturn,
} from "../../../hooks/details/details.hook.mts";
import style from "./details.module.css";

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
    case "fail":
      return <DetailsFail {...details} />;
    case "artwork":
      return <DetailsArtwork {...details} />;
    default:
      return <div>Loading...</div>;
  }
};

const DetailsFail: FC<UseArtworkDetailsFail> = ({ code }) => {
  return <div>{code}</div>;
};

const DetailsArtwork: FC<UseArtworkDetailsResolved> = ({ artwork }) => {
  return (
    <pre>
      <a href={artwork.infoUrl} target="_blank">
        Info
      </a>
      {JSON.stringify(artwork, null, 2)}
    </pre>
  );
};
