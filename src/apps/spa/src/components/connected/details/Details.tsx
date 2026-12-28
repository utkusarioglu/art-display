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
import Markdown from "markdown-to-jsx";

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

      <hgroup className={style.hgroup}>
        <h1 class={style.heading}>{artwork.title}</h1>
        <h2 class={style.heading}>{artwork.artist}</h2>
        <span class={style.heading}>{artwork.dateStr}</span>
        <span class={style.heading}>{artwork.artType}</span>
        <span class={style.heading}>
          {artwork.width}×{artwork.height} ({artwork.aspectRatio})
        </span>
      </hgroup>

      {artwork.origin ? (
        <section className={style.section}>
          <h3 className={style.sectionTitle}>Creation Location</h3>
          <span class={style.sectionTitle}>{artwork.origin}</span>
        </section>
      ) : null}

      {artwork.currentLocation ? (
        <section className={style.section}>
          <h3 className={style.sectionTitle}>Current Location</h3>
          <span class={style.sectionTitle}>{artwork.currentLocation}</span>
        </section>
      ) : null}

      <section className={style.section}>
        <h3 className={style.sectionTitle}>Source</h3>
        <span>
          {artwork.sourceFullName}{" "}
          <code className={style.code}>{artwork.sourceCode}</code>
        </span>
      </section>

      {artwork.description ? (
        <section className={style.section}>
          <h3 className={style.sectionTitle}>Description</h3>
          <Markdown
            options={{
              overrides: {
                a: {
                  props: {
                    className: style.mdLink,
                    target: "_blank",
                    rel: "noopener noreferrer",
                  },
                },
              },
            }}
          >
            {artwork.description}
          </Markdown>
          {/* <p className={style.description}>{artwork.description}</p> */}
        </section>
      ) : null}

      {[
        {
          title: "Genres",
          content: artwork.genres,
        },
        {
          title: "Styles",
          content: artwork.styles,
        },
        {
          title: "Tags",
          content: artwork.tags,
        },
        {
          title: "Media",
          content: artwork.mediums,
        },
        {
          title: "Venues",
          content: artwork.venues,
        },
      ].map(({ title, content }) =>
        content.length ? (
          <section className={style.section} key={title}>
            <h3 className={style.sectionTitle}>{title}</h3>
            {content.map(({ name }) => (
              <span className={style.normalizedName} key={name}>
                {name}
              </span>
            ))}
          </section>
        ) : null,
      )}

      {artwork.artistBiography ? (
        <section className={style.section}>
          <h3 className={style.sectionTitle}>{artwork.artist} Biography</h3>
          <Markdown
            options={{
              overrides: {
                a: {
                  props: {
                    className: style.mdLink,
                    target: "_blank",
                    rel: "noopener noreferrer",
                  },
                },
              },
            }}
          >
            {artwork.artistBiography}
          </Markdown>
          {/* <p className={style.description}>{artwork.description}</p> */}
        </section>
      ) : null}

      <div className={style.shim} />

      {artwork.references.map(({ type, description, url }) => (
        <div className={style.reference}>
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
          <button
            onClick={() => {
              window.navigator.share({
                title: artwork.title,
                text: url,
              });
            }}
            class={[
              style.button,
              type === "source_page"
                ? style.sourcePrimary
                : style.sourceSecondary,
            ].join(" ")}
          >
            Share
          </button>
        </div>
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
