import type { FC } from "preact/compat";
import {
  useArtworkDetails,
  type UseArtworkDetailsFail,
  type UseArtworkDetailsResolved,
} from "../../../hooks/details/details.hook.mts";

interface DetailsProps {
  id: string | undefined;
}

export const Details: FC<DetailsProps> = ({ id }) => {
  const details = useArtworkDetails(id);

  if (!details) return null;

  switch (details.type) {
    case "fail":
      return <DetailsFail {...details} />;
    case "artwork":
      return <DetailsArtwork {...details} />;
    default:
      return <div>wrong</div>;
  }
};

const DetailsFail: FC<UseArtworkDetailsFail> = ({ code }) => {
  return <div>{code}</div>;
};

const DetailsArtwork: FC<UseArtworkDetailsResolved> = ({ artwork }) => {
  return <div>{artwork.id}</div>;
};
