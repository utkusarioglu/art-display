import type { ComponentProps } from "preact";
import type { FC, PropsWithChildren } from "preact/compat";
import s from "./tree-row.module.css";
import type { ColorCodes } from "../types/common.mts";
import cn from "classnames";

type RowProps = ComponentProps<"button"> & {
  color: ColorCodes;
  level: number;
  expanded: boolean;
  rowType: "directory" | "sql";
  disabled: boolean;
  refresh: () => void;
};

export const TreeRow: FC<PropsWithChildren<RowProps>> = ({
  color,
  children,
  style,
  className,
  level,
  expanded,
  disabled,
  rowType,
  refresh,
  ...rest
}) => {
  return (
    <div className={s.container}>
      <button
        {...rest}
        disabled={disabled}
        style={{
          paddingLeft: `${level * 20}px`,
          "--color": `var(--color-${color})`,
        }}
        className={cn(s.button, rest.class, {
          expanded,
        })}
      >
        {children}
      </button>
      {rest["aria-selected"] === "true" && rowType === "sql" ? (
        <button disabled={disabled} onClick={() => refresh()}>
          Ref
        </button>
      ) : null}
    </div>
  );
};
