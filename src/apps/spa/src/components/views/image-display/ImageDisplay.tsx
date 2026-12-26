import { type FC } from "preact/compat";
import style from "./image-display.module.css";

interface ImageDisplayProps {
  src: string;
  backgroundEnabled: boolean;
  cursorDisabled: boolean;
  height?: string | number;
  attachAnchor?: boolean;
}

export const ImageDisplay: FC<ImageDisplayProps> = ({
  src,
  backgroundEnabled,
  cursorDisabled,
  attachAnchor = false,
  height = "100svh",
}) => {
  const imgStyle = {
    backgroundImage: `url(${src})`,
  };
  return (
    <div
      onClick={
        attachAnchor
          ? () => {
              window.open(src, "_blank", "noopener,noreferrer");
            }
          : undefined
      }
      className={style.imageContainer}
      style={{
        height,
        cursor: cursorDisabled ? "none" : attachAnchor ? "pointer" : "auto",
      }}
    >
      {backgroundEnabled ? (
        <div className={style.background} style={imgStyle} />
      ) : null}
      <div className={style.foreground} style={imgStyle} />
    </div>
  );
};
