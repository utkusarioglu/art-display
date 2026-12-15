import { useRandomArtwork } from "../../../hooks/artwork/artwork.hook.mts";
import { ArtworkDisplay } from "./artwork-display/ArtworkDisplay";
import { Frame } from "../../views/frame/Frame";
import type { FC } from "preact/compat";
import type { ArtworkRouteParams } from "../../../hooks/artwork-route-params/artwork-route-params.types.mts";

interface ArtworkProps extends ArtworkRouteParams {}

export const Artwork: FC<ArtworkProps> = ({ display }) => {
  const req = useRandomArtwork();

  if (req.type === "loading") {
    return <Frame type="loading" />;
  }

  if (req.type === "failed") {
    console.log(req);
    return (
      <Frame
        type="error"
        detail={(req.error.stack ?? req.error.toString()).split("\n")}
      />
    );
  }

  return (
    <>
      <ArtworkDisplay artwork={req.artwork} display={display} />
      {req.timeWarning ? <Frame type="warn" /> : null}
    </>
  );
};
