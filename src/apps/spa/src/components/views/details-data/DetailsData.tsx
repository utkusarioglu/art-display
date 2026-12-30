import { useState, type FC } from "preact/compat";
import type { ArtworkDetails } from "../../../hooks/details/details.hook.types.mts";
import { Row } from "../../elems/row/Row";
import { Button } from "../../elems/button/Button";
import { Json } from "../../views/json/Json";
import s from "./details-data.module.css";

interface DetailsDataProps {
  artwork: ArtworkDetails;
}

export const DetailsData: FC<DetailsDataProps> = ({ artwork }) => {
  const [dataOpen, setDataOpen] = useState(false);

  return (
    <Row color="gray-1">
      <Button
        color={dataOpen ? "green-1" : "gray-1"}
        padding="big"
        onClick={() => setDataOpen((v) => !v)}
      >
        Data
      </Button>
      {dataOpen ? (
        <pre className={s.pre}>
          <code>
            <Json code={JSON.stringify(artwork, null, 2)} />
          </code>
        </pre>
      ) : null}
    </Row>
  );
};
