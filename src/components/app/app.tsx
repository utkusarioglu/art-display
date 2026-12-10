import { useRandomArtwork } from "../../hooks/artwork/artwork.hook.mts";
import { ArtworkDisplay } from "../artwork-display/ArtworkDisplay";
import { Frame } from "../frame/Frame";
import style from "./app.module.css";

export const App = () => {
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
      <div className={style.hideCursor}></div>
    </>
  );
};
