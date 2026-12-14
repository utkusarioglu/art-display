import { Artwork } from "../../connected/artwork/Artwork";
import style from "./artwork.module.css";

export const ArtworkRoute = () => {
  return (
    <>
      <Artwork />
      <div className={style.hideCursor}></div>
    </>
  );
};
