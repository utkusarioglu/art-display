import type { ComponentProps } from "preact";
import type { FC } from "preact/compat";
import defaultStyle from "./button-link.module.css";
import type { ColorCodes } from "../types/common.mts";

type ButtonLinkProps = ComponentProps<"a"> & {
  color: ColorCodes;
  padding: "none" | "small" | "big";
  textAlign?: "center" | "left" | "right";
};

export const ButtonLink: FC<ButtonLinkProps> = ({
  children,
  color,
  className,
  padding,
  style,
  textAlign = "left",
  ...rest
}) => {
  return (
    <a
      className={[
        defaultStyle.button,
        `color-${color}`,
        defaultStyle[`padding-${padding}`],
      ].join(" ")}
      style={{
        "--color": `var(--color-${color})`,
        textAlign: textAlign,
        ...(typeof style === "object" && style !== null ? style : {}),
      }}
      {...rest}
    >
      {children}
    </a>
  );
};
