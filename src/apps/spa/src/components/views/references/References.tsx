import type { FC } from "preact/compat";
import type { ArtworkDetails } from "../../../hooks/details/details.hook.types.mts";
import defaultStyle from "./references.module.css";
import { Button } from "../../elems/button/Button";
import { Row } from "../../elems/row/Row";
import { ButtonLink } from "../../elems/button-link/ButtonLink";

interface ReferencesProps {
  references: ArtworkDetails["references"];
  title: string;
}

export const References: FC<ReferencesProps> = ({ references, title }) => {
  return (
    <div style={defaultStyle.container}>
      {references.map(({ type, description, url }) => (
        <Row
          color={type === "source_page" ? "blue-2" : "blue-3"}
          className={[
            defaultStyle.reference,
            //   defaultStyle.row,
            //   type === "source_page"
            //     ? defaultStyle.referencePrimary
            //     : defaultStyle.referenceSecondary,
          ].join(" ")}
        >
          <ButtonLink
            color={type === "source_page" ? "blue-1" : "blue-2"}
            padding="big"
            // class={[
            //   defaultStyle.button,
            //   type === "source_page"
            //     ? defaultStyle.sourcePrimary
            //     : defaultStyle.sourceSecondary,
            // ].join(" ")}
            href={url}
            target="_blank"
          >
            {description} ↗
          </ButtonLink>
          <Button
            color={type === "source_page" ? "blue-1" : "blue-2"}
            padding="big"
            onClick={() => {
              if (!window.navigator) {
                alert("Share isn't available");
              }
              window.navigator.share({
                title: title,
                text: url,
              });
            }}
            // class={[
            //   // style.button,
            //   type === "source_page"
            //     ? defaultStyle.sourcePrimary
            //     : defaultStyle.sourceSecondary,
            // ].join(" ")}
          >
            Share
          </Button>
        </Row>
      ))}
    </div>
  );
};
