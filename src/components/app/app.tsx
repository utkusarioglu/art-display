import { useRandomArtwork } from "../../hooks/artwork/artwork.hook.mts";
import { ArtworkDisplay } from "../artwork-display/ArtworkDisplay";
import style from "./app.module.css";

export const App = () => {
  const req = useRandomArtwork();

  if (req.type === "loading") {
    return <div className={style.loading}>loading...</div>;
  }

  if (req.type === "failed") {
    return <div>Failed.</div>;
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
      {req.timeWarning ? <div className={style.warn} /> : null}
    </>
  );
};
