import { useArtworkRouteParams } from "../../../hooks/artwork-route-params/artwork-route-params.mts";
import { Artwork } from "../../connected/artwork/Artwork";

export const ArtworkRoute = () => {
  const { display } = useArtworkRouteParams();

  return <Artwork display={display} />;
};
