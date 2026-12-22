import { useState, type FC } from "preact/compat";
import { useArtworkDetails } from "../../../hooks/details/details.hook.mts";
import {
  type UseArtworkDetailsResolved,
  type UseArtworkDetailsReturn,
} from "../../../hooks/details/details.hook.types.mts";
import style from "./details.module.css";
import { Frame } from "../../views/frame/Frame";
import { ImageDisplay } from "../../views/image-display/ImageDisplay";

const ankiFront = (val: string) =>
  `
:::image
- url: ${val}
`.trim();

type AnkiBack = UseArtworkDetailsResolved["artwork"];
// {
//   name: string;
//   artist: string;
//   creationDate: string;
//   style: string;
//   genre: string;
//   dimensions: string;
// }

const ankiBack = ({
  title,
  artist,
  origin,
  currentLocation,
  description,
  dateStr,
  artType,
}: AnkiBack) =>
  [
    ":::dl",
    ...[
      ["Name", title],
      ["Artist", artist],
      ["Origin", origin],
      ["Creation Date", dateStr],
      ["Current Location", currentLocation],
      ["Description", description],
      ["Art Type", artType],
      // ["Source", sourceCode],
    ]
      .filter(([_, v]) => !!v)
      .map(([n, v]) => `# ${n}\n${v}\n`),
  ].join("\n");

interface DetailsProps {
  imageId: string | undefined;
}

export const Details: FC<DetailsProps> = ({ imageId }) => {
  const details = useArtworkDetails(imageId);
  return (
    <div className={style.container}>
      <DetailsContent details={details} />
    </div>
  );
};

interface DetailsContentProps {
  details: UseArtworkDetailsReturn | null;
}

const DetailsContent: FC<DetailsContentProps> = ({ details }) => {
  if (!details) return null;

  switch (details.type) {
    case "error":
      return (
        <Frame
          type="error"
          detail={details.error.stack ?? details.error.toString()}
        />
      );
    case "artwork":
      return <DetailsArtwork {...details} />;
    default:
      return <div>Loading...</div>;
  }
};

const DetailsArtwork: FC<UseArtworkDetailsResolved> = ({ artwork }) => {
  const [dataOpen, setDataOpen] = useState(false);
  return (
    <>
      <ImageDisplay
        src={artwork.imageUrl}
        backgroundEnabled={true}
        cursorDisabled={false}
        height="50svh"
      />
      <div className={style.shim} />
      <h1 class={style.heading}>{artwork.title}</h1>
      <h2 class={style.heading}>{artwork.artist}</h2>
      <span class={style.heading}>{artwork.dateStr}</span>
      <span class={style.heading}>{artwork.artType}</span>
      <span class={style.heading}>
        {artwork.width}×{artwork.height} ({artwork.aspectRatio})
      </span>
      <span class={style.heading}>{artwork.origin}</span>
      <span class={style.heading}>{artwork.currentLocation}</span>
      <span class={style.heading}>{artwork.sourceCode}</span>
      <p className={style.description}>{artwork.description}</p>
      <a
        class={[style.button, style.buttonPrimary].join(" ")}
        href={artwork.sourceUrl}
        target="_blank"
      >
        Source ↗
      </a>
      <button
        className={[style.button, style.buttonSecondary].join(" ")}
        onClick={() => {
          navigator.clipboard.writeText(ankiFront(artwork.imageUrl));
        }}
      >
        Anki Front ⧉
      </button>
      <button
        className={[style.button, style.buttonSecondary].join(" ")}
        onClick={() => {
          navigator.clipboard.writeText(ankiBack(artwork));
        }}
      >
        Anki Back ⧉
      </button>
      <button
        className={[style.button, style.buttonSecondary].join(" ")}
        onClick={() => setDataOpen((v) => !v)}
      >
        Data
      </button>
      {dataOpen ? (
        <pre className={style.pre}>{JSON.stringify(artwork, null, 2)}</pre>
      ) : null}
    </>
  );
};
