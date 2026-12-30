import { type FC } from "preact/compat";
import type { ArtworkDetails } from "../../../hooks/details/details.hook.types.mts";
import s from "./normalized-name.module.css";
import { SectionWithContent } from "../../views/section-with-content/SectionWithContent";

interface NormalizedNamesProps {
  artwork: ArtworkDetails;
}

export const NormalizedNames: FC<NormalizedNamesProps> = ({ artwork }) => {
  return (
    <>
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
          <SectionWithContent
            Title={title}
            Content={content.map(({ name }) => (
              <span className={s.normalizedName} key={name}>
                {name}
              </span>
            ))}
          />
        ) : null,
      )}
    </>
  );
};
