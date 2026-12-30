import type { FC } from "preact/compat";
import type { ArtworkDetails } from "../../../hooks/details/details.hook.types.mts";
import s from "./anki.module.css";
import { Row } from "../../elems/row/Row";
import { Button } from "../../elems/button/Button";

interface AnkiProps {
  artwork: ArtworkDetails;
}

const ankiFront = (val: string) =>
  `
:::image
- url: ${val}
`.trim();

type AnkiBack = ArtworkDetails;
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

export const Anki: FC<AnkiProps> = ({ artwork }) => {
  return (
    <Row color="gray-1" className={[s.anki, s.row].join(" ")}>
      <div className={s.title}>Anki</div>
      <Button
        color="gray-2"
        padding="big"
        // className={[s.button, s.buttonSecondary].join(" ")}
        onClick={() => {
          navigator.clipboard.writeText(ankiFront(artwork.imageUrl));
        }}
      >
        Front ⧉
      </Button>
      <Button
        color="gray-2"
        padding="big"
        // className={[s.button, s.buttonSecondary].join(" ")}
        onClick={() => {
          navigator.clipboard.writeText(ankiBack(artwork));
        }}
      >
        Back ⧉
      </Button>
    </Row>
  );
};
