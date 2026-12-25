import { SERVER_URL } from "../../constants.mts";

export function useInteract(artworkId: string) {
  const interact = (interactType: string, artworkId: string) => {
    const url = new URL(SERVER_URL);
    url.pathname = "/api/interact";
    url.searchParams.append("interact-type", interactType);
    url.searchParams.append("artwork-id", artworkId);
    fetch(url)
      .then((v) => console.log(v))
      .catch((e) => console.log(e));
  };

  return {
    vibe: () => interact("vibe", artworkId),
    like: () => interact("like", artworkId),
    dislike: () => interact("dislike", artworkId),
  };
}
