import { useDetailsRouteParams } from "../../../hooks/details-route/details-route-params.mts";
import { Details } from "../../connected/details/Details";

export const DetailsRoute = () => {
  const { imageId } = useDetailsRouteParams();

  return <Details imageId={imageId} />;
};
