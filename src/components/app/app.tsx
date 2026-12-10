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
    return <Frame type="error" />;
  }

  const { dates } = req.artwork;

  const dateString = [
    dates.start,
    dates.end && dates.end !== dates.start && dates.end,
  ]
    .filter((v) => !!v)
    .join("-");

  return (
    <>
      <ArtworkDisplay artwork={{ ...req.artwork, dateString }} />;
      {req.timeWarning ? <Frame type="warn" /> : null}
      <div className={style.hideCursor}></div>
    </>
  );
};
