import { useDetailsRouteParams } from "../../../hooks/details-route/details-route-params.mts";
import { DetailsNav } from "../../connected/details-nav/DetailsNav";
import { Details } from "../../connected/details/Details";
import { Nav } from "../../connected/nav/Nav";

export const DetailsRoute = () => {
  const { imageId } = useDetailsRouteParams();
  return (
    <>
      <Nav>
        <DetailsNav />
      </Nav>
      <Details imageId={imageId} />
    </>
  );
};
