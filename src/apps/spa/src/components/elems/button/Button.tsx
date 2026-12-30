import type { ComponentProps } from "preact";
import type { FC } from "preact/compat";
import defaultStyle from "./button.module.css";
import type { ColorCodes } from "../types/common.mts";

type ButtonProps = ComponentProps<"button"> & {
  color: ColorCodes;
  padding: "none" | "small" | "big";
};

export const Button: FC<ButtonProps> = ({
  children,
  color,
  className,
  padding,
  style,
  ...rest
}) => {
  return (
    <button
      className={[
        defaultStyle.button,
        `color-${color}`,
        defaultStyle[`padding-${padding}`],
      ].join(" ")}
      style={{
        "--color": `var(--color-${color})`,
        ...(typeof style === "object" && style !== null ? style : {}),
      }}
      {...rest}
    >
      {children}
    </button>
  );
};
