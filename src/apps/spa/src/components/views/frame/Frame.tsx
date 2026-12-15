import type { FC } from "preact/compat";
import style from "./frame.module.css";

interface FrameProps {
  type: "loading" | "error" | "warn";
  detail?: any;
}

export const Frame: FC<FrameProps> = ({ type, detail }) => {
  return (
    <>
      <div
        className={[style.frameBorder, style[type]]
          .filter((v) => v !== undefined)
          .join(" ")}
      ></div>
      <span className={style.frameText}>{type}</span>
      {detail ? (
        <pre className={style.detail}>{JSON.stringify(detail, null, 2)}</pre>
      ) : null}
    </>
  );
};
