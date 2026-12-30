import type { ComponentProps } from "preact";
import type { FC, PropsWithChildren } from "preact/compat";
import defaultStyle from "./row.module.css";
import type { ColorCodes } from "../types/common.mts";

type RowProps = ComponentProps<"div"> & {
  color: ColorCodes;
  // padding: "none" | "small" | "big";
};

export const Row: FC<PropsWithChildren<RowProps>> = ({
  color,
  children,
  style,
  className,
  ...rest
}) => {
  return (
    <div
      className={[defaultStyle.container, className]
        .filter((v) => v !== undefined)
        .join(" ")}
      style={{
        "--color": `var(--color-${color})`,
        ...(typeof style === "object" && style !== null ? style : {}),
      }}
      {...rest}
    >
      {children}
    </div>
  );
};
