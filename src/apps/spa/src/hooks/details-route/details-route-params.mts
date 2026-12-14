import { useParams } from "wouter-preact";

interface DetailsRouteParams {
  id: string | undefined;
}

export function useDetailsRouteParams(): DetailsRouteParams {
  const params = useParams();

  return {
    id: params.id,
  };
}
