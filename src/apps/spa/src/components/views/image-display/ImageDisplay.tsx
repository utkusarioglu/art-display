import { type FC } from "preact/compat";
import style from "./image-display.module.css";

interface ImageDisplayProps {
  src: string;
  backgroundEnabled: boolean;
  cursorDisabled: boolean;
  height?: string | number;
}

export const ImageDisplay: FC<ImageDisplayProps> = ({
  src,
  backgroundEnabled,
  cursorDisabled,
  height = "100svh",
}) => {
  const imgStyle = {
    backgroundImage: `url(${src})`,
  };
  return (
    <div
      className={style.imageContainer}
      style={{ height, cursor: cursorDisabled ? "none" : "auto" }}
    >
      {backgroundEnabled ? (
        <div className={style.background} style={imgStyle} />
      ) : null}
      <div className={style.foreground} style={imgStyle} />
    </div>
  );
};
