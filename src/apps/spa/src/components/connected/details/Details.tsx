import { useState, type FC } from "preact/compat";
import { useArtworkDetails } from "../../../hooks/details/details.hook.mts";
import {
  type UseArtworkDetailsResolved,
  type UseArtworkDetailsReturn,
} from "../../../hooks/details/details.hook.types.mts";
import style from "./details.module.css";
import { Frame } from "../../views/frame/Frame";
import { ImageDisplay } from "../../views/image-display/ImageDisplay";
import { useInteract } from "../../../hooks/interact/interact.mts";
import { Json } from "../../views/json/Json";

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
  genres,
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
      ["Genres", genres.map(({ name }) => name).join(", ")],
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
  const interact = useInteract(artwork);
  return (
    <>
      <ImageDisplay
        src={artwork.imageUrl}
        backgroundEnabled={true}
        cursorDisabled={false}
        height="50svh"
        attachAnchor={true}
      />
      <div className={style.interact}>
        <button
          onClick={interact.vibe}
          className={[style.interactButton, style.interactVibe].join(" ")}
        >
          Vibe
        </button>
        <button
          onClick={interact.like}
          className={[style.interactButton, style.interactLike].join(" ")}
        >
          Like
        </button>
        <button
          onClick={interact.dislike}
          className={[style.interactButton, style.interactDislike].join(" ")}
        >
          Dislike
        </button>
        <button
          className={[style.interactButton, style.interactDownload].join(" ")}
          onClick={interact.download}
        >
          Download ▼
        </button>
      </div>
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

      <h3>Source</h3>
      <span class={style.heading}>{artwork.sourceCode}</span>

      <h3>Description</h3>
      <p className={style.description}>{artwork.description}</p>

      <h3>Genres</h3>
      {artwork.genres.map(({ name }) => (
        <span key={name}>{name}</span>
      ))}

      <div className={style.shim} />

      {artwork.references.map(({ type, description, url }) => (
        <a
          class={[
            style.button,
            type === "source_page"
              ? style.sourcePrimary
              : style.sourceSecondary,
          ].join(" ")}
          href={url}
          target="_blank"
        >
          {description} ↗
        </a>
      ))}

      <div className={style.anki}>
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
      </div>
      <button
        className={[
          style.button,
          dataOpen ? style.buttonEnabled : style.buttonSecondary,
        ].join(" ")}
        onClick={() => setDataOpen((v) => !v)}
      >
        Data
      </button>
      {dataOpen ? (
        <pre className={style.pre}>
          <code>
            <Json code={JSON.stringify(artwork, null, 2)} />
          </code>
        </pre>
      ) : null}
    </>
  );
};
