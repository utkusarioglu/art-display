import { useParams } from "wouter-preact";

interface DetailsRouteParams {
  imageId: string | undefined;
}

export function useDetailsRouteParams(): DetailsRouteParams {
  const params = useParams();

  return {
    imageId: params.imageId,
  };
}
