import { useParams } from "wouter-preact";
import { Details } from "../../connected/details/Details";

export const DetailsRoute = () => {
  const params = useParams();
  return <Details id={params.id} />;
};
