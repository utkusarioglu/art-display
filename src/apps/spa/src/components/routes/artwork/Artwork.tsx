import { useArtworkRouteParams } from "../../../hooks/artwork-route-params/artwork-route-params.mts";
import { Artwork } from "../../connected/artwork/Artwork";
import style from "./artwork.module.css";

export const ArtworkRoute = () => {
  const { display } = useArtworkRouteParams();

  console.log({ display });

  return (
    <>
      <Artwork display={display} />
      {display.cursor ? null : <div className={style.hideCursor} />}
    </>
  );
};
