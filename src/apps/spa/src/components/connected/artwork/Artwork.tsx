import { useRandomArtwork } from "../../../hooks/artwork/artwork.hook.mts";
import { ArtworkDisplay } from "./artwork-display/ArtworkDisplay";
import { Frame } from "../../views/frame/Frame";

export const Artwork = () => {
  const req = useRandomArtwork();

  if (req.type === "loading") {
    return <Frame type="loading" />;
  }

  if (req.type === "failed") {
    console.log(req);
    return <Frame type="error" />;
  }

  return (
    <>
      <ArtworkDisplay artwork={{ ...req.artwork }} />;
      {req.timeWarning ? <Frame type="warn" /> : null}
    </>
  );
};
