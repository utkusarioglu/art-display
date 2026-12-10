import type { FC } from "preact/compat";
import style from "./frame.module.css";

interface FrameProps {
  type: "loading" | "error" | "warn";
}

export const Frame: FC<FrameProps> = ({ type }) => {
  return (
    <>
      <div
        className={[style.frameBorder, style[type]]
          .filter((v) => v !== undefined)
          .join(" ")}
      ></div>
      <span className={style.frameText}>{type}</span>
    </>
  );
};
