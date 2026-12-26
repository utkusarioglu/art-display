import { SERVER_URL } from "../../constants.mts";
import type { UseArtworkDetailsResolved } from "../details/details.hook.types.mts";

export function useInteract(artwork: UseArtworkDetailsResolved["artwork"]) {
  const artworkId = artwork.artworkId;
  const interact = (interactType: string, artworkId: string) => {
    const url = new URL(SERVER_URL);
    url.pathname = "/api/interact";
    url.searchParams.append("interact-type", interactType);
    url.searchParams.append("artwork-id", artworkId);
    fetch(url)
      .then((v) => console.log(v))
      .catch((e) => console.log(e));
  };

  const download = async () => {
    const downloadName =
      [artwork.title, artwork.artist].filter((v) => !!v).join(" - ") +
      artwork.extname;

    const href = new URL(artwork.imageUrl);
    href.searchParams.append("download", "true");
    const response = await fetch(href);
    const blob = await response.blob();
    const url = URL.createObjectURL(blob);

    const a = document.createElement("a");
    a.href = url;
    a.download = downloadName;
    a.click();

    URL.revokeObjectURL(url);
  };

  return {
    vibe: () => interact("vibe", artworkId),
    like: () => interact("like", artworkId),
    dislike: () => interact("dislike", artworkId),
    download,
  };
}
