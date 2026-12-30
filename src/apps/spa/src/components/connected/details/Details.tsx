import { type FC } from "preact/compat";
import { useArtworkDetails } from "../../../hooks/details/details.hook.mts";
import {
  type UseArtworkDetailsResolved,
  type UseArtworkDetailsReturn,
} from "../../../hooks/details/details.hook.types.mts";
import style from "./details.module.css";
import { Frame } from "../../views/frame/Frame";
import { ImageDisplay } from "../../views/image-display/ImageDisplay";
import { Interact } from "../interact/Interact";
import { References } from "../../views/references/References";
import { Anki } from "../../views/anki/Anki";
import { DetailsData } from "../../views/details-data/DetailsData";
import { NormalizedNames } from "./NormalizedNames";
import { SectionWithContent } from "../../views/section-with-content/SectionWithContent";
import { DetailsHGroup } from "./DetailsHGroup";
import { SectionWithMdContent } from "../../views/section-with-markdown-content/SectionWIthMdContent";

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
  return (
    <>
      <ImageDisplay
        src={artwork.imageUrl}
        backgroundEnabled={true}
        cursorDisabled={false}
        height="50svh"
        attachAnchor={true}
      />
      <Interact artwork={artwork} />
      <DetailsHGroup artwork={artwork} />

      {artwork.origin ? (
        <SectionWithContent
          Title="Creation Location"
          Content={artwork.origin}
        />
      ) : null}
      {artwork.currentLocation ? (
        <SectionWithContent
          Title="Current Location"
          Content={artwork.currentLocation}
        />
      ) : null}

      <SectionWithContent
        Title="Source"
        Content={
          <span>
            {artwork.sourceFullName}{" "}
            <code className={style.code}>{artwork.sourceCode}</code>
          </span>
        }
      />
      {artwork.description ? (
        <SectionWithMdContent
          Title="Description"
          content={artwork.description}
        />
      ) : null}

      <NormalizedNames artwork={artwork} />
      {artwork.artistBiography ? (
        <SectionWithMdContent
          Title={`${artwork.artist} Biography`}
          content={artwork.artistBiography}
        />
      ) : null}
      <div className={style.shim} />
      <References title={artwork.title} references={artwork.references} />
      <Anki artwork={artwork} />
      <DetailsData artwork={artwork} />
    </>
  );
};
